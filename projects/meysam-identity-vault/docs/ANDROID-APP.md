# Android Application Track

## Delivery strategy
Start with the responsive owner console as a web application, then package the reviewed web runtime using a thin Android shell (Capacitor or a Trusted Web Activity depending on deployment constraints). Do not ship a fake-native wrapper before identity and storage boundaries are ready.

## Native capabilities
- OS-backed secure storage for refresh/session material (never plain SharedPreferences or web localStorage).
- Biometric unlock as a local convenience gate, not a replacement for server authentication.
- Android share target for evidence intake.
- Export/share CV and approved project case studies.
- Offline public portfolio and encrypted local draft vault after cryptographic review.
- App links for Google sign-in callback and controlled return to the app.

## Build gates
- Register Android package ID and signing key; store signing material outside Git.
- Configure Google OAuth Android client and verified app signing fingerprints.
- Implement backend OIDC verification and allowlist before enabling login.
- Test backup/restore, token revocation, offline behavior, app upgrade and device loss.
- Produce signed APK/AAB only in a controlled CI release job.

## Current status
Native Android source, signing, OAuth registration, backend and APK/AAB are **NOT IMPLEMENTED / BLOCKED**. The repository currently contains a responsive owner-console web prototype, not a native Android binary.
