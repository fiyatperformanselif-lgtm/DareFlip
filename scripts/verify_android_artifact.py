from pathlib import Path
import argparse, datetime, hashlib, json, re, struct, subprocess, zipfile
import xml.etree.ElementTree as ET
ANDROID_NS = "http://schemas.android.com/apk/res/android"
def android_attr(name):
    return "{" + ANDROID_NS + "}" + name

def verify(args):
    artifact = Path(args.artifact).resolve()
    web = Path(args.web_dir).resolve()
    receipt = {'schema': 1, 'kind': 'signed-aab', 'platform': 'android',
               'artifactSha256': hashlib.sha256(artifact.read_bytes()).hexdigest(),
               'verifiedAt': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    with zipfile.ZipFile(artifact) as archive:
        if archive.testzip() is not None:
            raise ValueError('Corrupt AAB ZIP')
        names = archive.namelist()
        if len(names) != len(set(names)) or any(Path(n).is_absolute() or '..' in Path(n).parts for n in names):
            raise ValueError('Ambiguous or unsafe AAB paths')
        bundletool = Path(args.bundletool).resolve()
        if hashlib.sha256(bundletool.read_bytes()).hexdigest() != 'a099cfa1543f55593bc2ed16a70a7c67fe54b1747bb7301f37fdfd6d91028e29':
            raise ValueError('Official bundletool checksum mismatch')
        dump = subprocess.run(['java', '-jar', str(bundletool), 'dump', 'manifest', '--bundle=' + str(artifact), '--module=base'],
                              check=True, text=True, capture_output=True)
        manifest = ET.fromstring(dump.stdout)
        app = manifest.find('application')
        sdk = manifest.find('uses-sdk')
        actual = {'bundleId': manifest.get('package'), 'version': manifest.get(android_attr('versionName')),
                  'buildNumber': manifest.get(android_attr('versionCode')),
                  'minSdk': sdk.get(android_attr('minSdkVersion')),
                  'targetSdk': sdk.get(android_attr('targetSdkVersion'))}
        if (actual['bundleId'], actual['version'], actual['buildNumber']) != (args.app_id, args.version, args.version_code):
            raise ValueError('Packaged AAB identity/version mismatch: ' + str(actual))
        if actual['minSdk'] != '24' or int(actual['targetSdk']) < 36:
            raise ValueError('Review packaged Android SDK declarations')
        for key in ['allowBackup', 'usesCleartextTraffic']:
            if app.get(android_attr(key)) != 'false':
                raise ValueError('Expected disabled ' + key)
        if app.get(android_attr('debuggable'), 'false') != 'false':
            raise ValueError('Release cannot be debuggable')
        metadata = {item.get(android_attr('name')): item.get(android_attr('value')) for item in app.findall('meta-data')}
        if args.admob_app_id:
            if metadata.get('com.google.android.gms.ads.APPLICATION_ID') != args.admob_app_id:
                raise ValueError('Packaged native AdMob app ID mismatch')
            if metadata.get('com.google.android.gms.ads.DELAY_APP_MEASUREMENT_INIT') != 'true':
                raise ValueError('Native advertising measurement must remain delayed')
        permissions = sorted({item.get(android_attr('name')) for item in manifest.findall('uses-permission')})
        allowed = {'android.permission.INTERNET', 'android.permission.ACCESS_NETWORK_STATE',
                   'android.permission.VIBRATE', 'android.permission.WAKE_LOCK', 'com.google.android.gms.permission.AD_ID',
                   'android.permission.ACCESS_ADSERVICES_AD_ID', 'android.permission.ACCESS_ADSERVICES_ATTRIBUTION',
                   'android.permission.ACCESS_ADSERVICES_TOPICS', args.app_id + '.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION'}
        if set(permissions) - allowed:
            raise ValueError('Review unexpected permissions: ' + ', '.join(set(permissions) - allowed))
        native_config = json.loads(archive.read('base/assets/capacitor.config.json'))
        if native_config.get('appId') != args.app_id or native_config.get('server', {}).get('url'):
            raise ValueError('Native identity or remote development-server URL mismatch')
        plugins = json.loads(archive.read('base/assets/capacitor.plugins.json'))
        if args.admob_app_id and not any('admob' in str(plugin).lower() for plugin in plugins):
            raise ValueError('Native AdMob plugin missing')
        count = 0
        payload = bytearray()
        for file in sorted(web.rglob('*')):
            if not file.is_file():
                continue
            relative = file.relative_to(web).as_posix()
            data = file.read_bytes()
            if archive.read('base/assets/public/' + relative) != data:
                raise ValueError('Packaged web file differs: ' + relative)
            payload.extend(relative.encode() + b'\0' + hashlib.sha256(data).digest())
            count += 1
        bundled_js = b'\n'.join(archive.read(n) for n in names if n.startswith('base/assets/public/') and n.endswith('.js'))
        for unit in args.ad_unit_id:
            if unit.encode() not in bundled_js:
                raise ValueError('Expected Android ad unit missing from web payload: ' + unit)
        libraries = [n for n in names if n.endswith('.so')]
        for name in libraries:
            raw = archive.read(name)
            if len(raw) < 64 or raw[:4] != b'\x7fELF' or raw[4] not in (1, 2) or raw[5] != 1:
                raise ValueError('Review native ELF format: ' + name)
            wide = raw[4] == 2
            first = struct.unpack_from('<Q' if wide else '<I', raw, 32 if wide else 28)[0]
            size, total = struct.unpack_from('<HH', raw, 54 if wide else 42)
            for index in range(total):
                offset = first + size * index
                if offset + (56 if wide else 32) > len(raw):
                    raise ValueError('Truncated ELF header')
                alignment = struct.unpack_from('<Q' if wide else '<I', raw, offset + (48 if wide else 28))[0]
                if struct.unpack_from('<I', raw, offset)[0] == 1 and alignment < 16384:
                    raise ValueError('Native library lacks 16 KB load alignment: ' + name)
        receipt.update(actual)
        receipt.update({'permissions': permissions, 'packagedManifestVerified': True,
                        'webPayloadVerified': True, 'webFilesVerified': count,
                        'webPayloadSha256': hashlib.sha256(payload).hexdigest(),
                        'nativeLibraries': len(libraries),
                        'pageSize16k': 'no bundled native libraries' if not libraries else 'ELF load alignment verified'})
    result = subprocess.run(['jarsigner', '-J-Duser.language=en', '-J-Duser.country=US', '-verify', '-certs', str(artifact)],
                            check=True, text=True, capture_output=True)
    if 'jar verified.' not in result.stdout or 'unsigned' in (result.stdout + result.stderr).lower():
        raise ValueError('AAB signature validation failed')
    result = subprocess.run(['keytool', '-J-Duser.language=en', '-J-Duser.country=US', '-printcert', '-jarfile', str(artifact)],
                            check=True, text=True, capture_output=True)
    match = re.search(r'SHA256:\s*([0-9A-F:]+)', result.stdout)
    fingerprint = match.group(1).replace(':', '') if match else ''
    if fingerprint != args.certificate_sha256.replace(':', '').upper():
        raise ValueError('Unexpected AAB upload certificate')
    receipt.update({'signatureVerified': True, 'signingCertificateSha256': fingerprint})
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Verify the actual signed Android App Bundle using JDK tools and packaged metadata.')
    for name in ['artifact', 'web-dir', 'app-id', 'version', 'version-code', 'certificate-sha256', 'output', 'bundletool']:
        parser.add_argument('--' + name, required=True)
    parser.add_argument('--admob-app-id')
    parser.add_argument('--ad-unit-id', action='append', default=[])
    verify(parser.parse_args())
