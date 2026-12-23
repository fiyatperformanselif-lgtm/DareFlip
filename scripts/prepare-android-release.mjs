import { spawnSync } from "node:child_process";
import { loadEnv } from "vite";
import { checkRelease } from "./release-checks.mjs";

const root = process.cwd();
const env = { ...loadEnv("production", root, ""), ...process.env };
if (env.NODE_ENV && env.NODE_ENV !== "production")
  throw new Error("Android store preparation requires NODE_ENV=production.");
const releaseEnv = { ...env, NODE_ENV: "production", VITE_USER_NODE_ENV: "production" };
const result = checkRelease({ root, env: releaseEnv, platform: "android", profile: "production-ads" });
for (const warning of result.warnings) console.warn(warning);
if (result.issues.length) throw new Error(result.issues.join("\n"));
for (const [command, args] of [["npm", ["run", "build"]], ["npx", ["--no-install", "cap", "sync", "android"]]]) {
  const child = spawnSync(command, args, { cwd: root, env: releaseEnv, stdio: "inherit" });
  if (child.error) throw child.error;
  if (child.status !== 0) process.exit(child.status ?? 1);
}
console.log("Android web payload synced. Signed-AAB verification and native-device testing remain separate steps.");
