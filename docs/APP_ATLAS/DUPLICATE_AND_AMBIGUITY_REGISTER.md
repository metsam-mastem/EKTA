# Duplicate and Ambiguity Review Register

**Status:** open review queue. This is not a deduplicated list.

## Repeated labels in the initial extraction

The following labels appear more than once in the OCR/visual register or may represent multiple app editions:
- CodeWords
- Dropbox
- DeepSeek
- Devs.ai
- Grok
- HTML to APK
- Instagram
- InSaver
- JARYAN MOTION
- OpenCode-related names and clients
- Screenshot / long-capture utilities
- SVG Viewer / SVG Editor variants
- Termux and Termux companion/tool labels

The full observation ledger preserves occurrences independently. These labels must not be merged on spelling alone.

## Repeated labels in screenshot 4

The visual transcription includes repeated or similar labels such as:
- ساعت
- گالری
- مدیریت فایل‌ها
- AI Chat
- AI Chatbot
- AI Hub / AI HUB / AIHub
- Aloha
- AnyClaw
- Clipboard
- ChatGPT
- CodeWords
- Copilot

## Ambiguity classes

1. **Same label, different icon:** likely separate products or clones; inspect publisher and package ID.
2. **Same icon, different label:** may be rebrand, shortcut, folder, or OCR error.
3. **Same product, different edition:** free/pro, beta/stable, or regional package.
4. **Clipped suffix:** preserve exact visible fragment; do not autocomplete without evidence.
5. **Persian OCR ambiguity:** compare original crop visually and preserve raw script.
6. **Folder/system shortcut:** record as a visible launcher object but do not force it into the application identity table.
7. **Alphabet overlap:** same app may be present in adjacent stitched captures.

## Resolution record

For each candidate pair, record:
- observation IDs;
- icon/crop comparison;
- visible label comparison;
- publisher;
- package IDs;
- official listing URLs;
- decision: same app, separate apps, variant, folder/shortcut, or unresolved;
- reviewer and date.

No pair is merged until the decision has supporting evidence.
