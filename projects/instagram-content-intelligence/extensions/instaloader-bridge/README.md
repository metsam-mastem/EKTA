# Instaloader Intelligence Bridge

Extension ID: EKTA-ICI-INSTALOADER
Version: 0.1.1
Status: LOCAL_INTERACTIVE_LOGIN_DESIGN / PROFILE_ADAPTER_PENDING

## Personal-account authentication

Selected route: Instaloader's local interactive login. This route does not require Meta OAuth or a Meta developer app.

The intended local flow is:
1. Install the optional Instaloader dependency.
2. Run the EKTA local login command with the Instagram username.
3. Enter the password only into the hidden local terminal prompt.
4. Enter a two-factor code in that same terminal if Instagram requests it.
5. Verify the authenticated username and save the Instaloader session locally.
6. Reuse the local session for later supported operations.

Do not pass passwords as command-line arguments, environment variables, chat messages or tool parameters. Never upload or commit a session file. A session file is a bearer credential and must be treated as sensitive authentication material.

## Important implementation status

The plugin manifest now selects local interactive Instaloader login for Personal accounts. The actual EKTA login CLI, session persistence module, account status operation, profile adapter and resumable collection worker have NOT yet been implemented or tested. Do not treat this manifest change as a working login flow.

## Platform and account risk

Instaloader is a third-party client, not an Instagram-approved login product. Instagram warns that unauthorized automated access or collection, including while logged in, can lead to restrictions. Stop if Instagram presents a challenge, checkpoint, login approval or rate limit. No proxy rotation, stealth mode, challenge bypass or account rotation is permitted.

A Personal login does not grant permission to access another private account. The selected login method does not guarantee access to arbitrary third-party profiles.

## Safety and data handling

- Never request passwords, cookies or session files in chat.
- Keep session files and downloaded media outside Git and cloud-synced folders.
- Stop on login-required, private-content, challenge, checkpoint or rate-limit responses.
- Public visibility is not copyright permission or permission for commercial reuse.
- All profile-level collection must be bounded, provenance-preserving and explicitly approved for purpose and retention.

See ARCHITECTURE_REVERSE_ENGINEERING.md and the instaloader-profile-intelligence Skill.
