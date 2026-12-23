# Instagram Audio Asset Policy

## 1. Audio object classes

| Class | Meaning | Typical source |
|---|---|---|
| Licensed catalog music | Track offered for eligible platform reuse | Instagram music catalog |
| Original sound | Sound associated with a creator's Reel | User-created or user-uploaded audio |
| Embedded source audio | Audio already present inside a supplied video file | User-provided media |
| Preview rendition | Short preview returned by provider | Temporary preview URL |
| Full master recording | Full-length source recording | Rights-holder / licensed distributor |

These classes are not interchangeable. An `audio_id` is a platform reference, not a downloadable file.

## 2. Upload-Post behavior

The documented Instagram audio read supports:
- `audio_type=music` or `original_sound`;
- trending results when no search query is supplied;
- search by title, artist or keywords;
- lookup of one item by `audio_id`;
- metadata including ID, title, artist, duration and a preview link.

The publishing route can attach an eligible `audio_id` to an Instagram Reel, with separate music and source-video volume controls. This does not imply that the API returns the full source recording.

## 3. Download and ZIP decision

The EKTA Upload-Post adapter does not download or package the catalog previews. Reasons:
- preview URLs are not a grant to download or redistribute the master;
- preview URLs may expire;
- a preview can be limited in duration/quality;
- music licensing is scoped by platform, account, territory, format and use;
- an archive of third-party tracks could create copyright and platform-terms exposure.

Allowed archive content:
- metadata JSON;
- source URL / preview URL as a transient reference, with capture time;
- user-owned audio supplied by the user;
- audio with documented license/permission for the intended use;
- generated original audio with an appropriate project/license record.

## 4. ZIP package format for authorized assets

For assets with confirmed rights, the future exporter may create:
- `manifest.json`: asset ID, title, creator, source, license, permitted uses, captured time, checksum;
- `metadata/`: JSON records;
- `audio/`: authorized user-provided/licensed files only;
- `checksums.sha256`;
- `README.md`: rights and provenance summary.

No audio file is added if the license field is absent, ambiguous or incompatible with the intended use.

## 5. Audio intelligence pipeline

Future processing stages:
1. metadata normalization;
2. deduplication by platform audio ID and normalized title/artist;
3. preview playback (not download);
4. optional user-supplied file intake;
5. technical analysis: duration, codec, sample rate, channels, loudness, BPM/key only where legally and technically available;
6. semantic tags: genre, mood, instrumentation, language, use-case;
7. rights metadata and platform eligibility;
8. matching against user content brief;
9. Reel composition plan and publication approval.

## 6. Status vocabulary

- `METADATA_AVAILABLE`: provider returned track metadata.
- `PREVIEW_LINK_AVAILABLE`: provider returned a preview URL.
- `PREVIEW_EXPIRED`: preview no longer resolves.
- `USER_FILE_PRESENT`: a user-supplied audio file exists.
- `RIGHTS_VERIFIED`: evidence supports the intended use.
- `RIGHTS_UNKNOWN`: no sufficient license evidence.
- `DOWNLOAD_NOT_SUPPORTED`: no documented full-file download capability.
