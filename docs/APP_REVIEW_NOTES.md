# App Review notes draft

The publisher's 1 December 2026 App Store Connect screenshots show **iOS App 1.0**, binary **0.1.0 (4)**, rejected under **2.1.0 Performance: App Completeness**. The full message is **Guideline 2.1 - Information Needed - New App Submission**: Apple requests a physical-device screen recording on the latest OS and six explanatory items in App Review Information > Notes. No specific crash or reproducible defect is described in that message. The listing/binary version difference is visible in the actual submission and is not identified as the rejection cause.

The response templates and physical-device recording instructions are in [the 2.1 response packet](../release/app-store/review-2.1-2026-12-01/README_TR.md). They remain drafts until the actual video URL, device model and installed OS are supplied. The publisher answered `18.7.8`, then `27.2.1` to the update question; the latter's installed/available status is unconfirmed. No physical video, native test pass, resubmission or Apple approval is claimed here. The older `release/app-store/en-US/review_notes.txt` is preserved as the pre-response generic note, not the completed six-item response.

The following source-based notes describe the bundled content and selected iOS advertising configuration. Earlier user-reported name-entry zoom, skip and resume checks refer to historical build 3, not newly verified build 4 behavior.

## Reviewer access

No sign-in, account, backend or special reviewer access is required. Core gameplay works offline after installation. Settings contains language, privacy, terms, support and advertising preferences. English and Turkish card editions are complete; other listed languages can have disclosed English fallback. The app does not claim 5,000 completed cards.

## Private adult partner mode

The Flirty 18+ mode is intended for private intimate sexual play between exactly two consenting adult partners. Its bundled deck includes sexual prompts and descriptions of sexual activities. Please assess this mode directly under the applicable content rules; these notes do not certify suitability under Guideline 1.1.4.

To inspect it, select Flirty 18+, enter two fictitious player names, make each player's gender choice (including the option not to disclose), and complete both separate age/participation confirmations. Choose a difficulty, begin the session and select Truth or Dare. Cards can always be skipped without a penalty, and play can be stopped at any time. The confirmations and skip control are gameplay safeguards, not a claimed content-policy exception.

Random mode excludes private Flirty cards. Favorites and existing saves can retain earlier bundled card editions. There is no reviewer-specific behavior, hidden unlock after approval, remote content switch or special access code. The publisher requested preserving this deck for review rather than disguising it as a generic group icebreaker. The active catalog and both archives are included in the hash-bound technical assessment.

## Advertising

The store candidate is configured with the publisher's real iOS AdMob app and Banner/Interstitial/Rewarded unit IDs. Advertising is optional and requires the user to open the advertising preference flow; the app gates SDK initialization and ad requests on UMP `canRequestAds`. The current interface does not directly request ATT (`attOptIn:false`); published UMP IDFA messages can separately present ATT, so the actual AdMob message configuration must be considered. The app requests nonpersonalized ads, which alone does not establish that no data is collected or used for tracking.

Banners are limited to eligible nonsensitive menus. Interstitials appear only at eligible natural breaks after the first five cards, with a minimum 120-second interval. Ads are excluded from private/sensitive contexts. Optional rewarded ads unlock bonus content only after an earned-reward callback; dismissal does not earn a reward. Unavailable ads never prevent core play or skipping.

An earlier publisher AdMob screenshot showed that application review was still required and the public store listing had not yet been linked. Its present account state, actual ad delivery, approval and regional consent-message configuration have not been independently verified here. Google review and Apple review are separate processes.

## Publisher contact

- Publisher: IzarGames
- Support: info@izargames.com
- Privacy: https://dareflip.izargames.com/dareflip/privacy.html
- Support page: https://dareflip.izargames.com/dareflip/support.html

Before submission, the publisher must enter the candidate's actual version/build, truthful age/privacy/export answers and screenshots captured from the native release candidate. Public availability remains conditional on the publisher's submission and Apple's decision.
