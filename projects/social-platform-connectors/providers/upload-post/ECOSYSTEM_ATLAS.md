# Social Platform and Open-Source Ecosystem Atlas

Assessment date: 2026-12-23. This is a platform and integration taxonomy, not a claim that every service has a stable public API or is supported by Upload-Post.

## 1. Network classes

| Class | Platforms / projects | Primary content model |
|---|---|---|
| Visual creator networks | Instagram, Pinterest, Pixelfed | Photos, carousels, short video, visual collections |
| Short-video networks | TikTok, YouTube Shorts, Instagram Reels, Snapchat Spotlight | Vertical video, music, trends |
| General social graphs | Facebook, X, Threads, Bluesky | Profiles, posts, replies, reposts, follows |
| Professional networks | LinkedIn | Professional identity, company pages, documents, posts |
| Federated microblogging | Mastodon, Pleroma, Akkoma, Misskey, Firefish | ActivityPub posts, follows, federation |
| Federated photo/video | Pixelfed, PeerTube | Photo sharing and video hosting |
| Federated communities | Lemmy, Kbin forks / Mbin | Topic communities and threaded discussions |
| Long-form publishing | WordPress, Ghost, Write.as, Medium | Articles, newsletters, blogs |
| Live streaming | Twitch, YouTube Live, PeerTube live extensions | Live video, VOD, chat |
| Messaging communities | Telegram, Discord, WhatsApp Channels/Business | Channels, groups, DMs, automation |
| Audio communities | SoundCloud, Bandcamp, Funkwhale, Audius | Tracks, mixes, podcasts, music communities |
| Event / local networks | Meetup, Mobilizon, Google Business Profile | Events, local discovery, reviews |
| Q&A / knowledge communities | Reddit, Stack Exchange, Discourse | Questions, forums, community knowledge |

## 2. Open and self-hostable social platforms

| Platform | Core role | Protocol / integration note | Repository / source |
|---|---|---|---|
| Mastodon | Federated microblogging | ActivityPub; REST API | https://github.com/mastodon/mastodon |
| Pixelfed | Federated photo sharing | ActivityPub; Instagram-like visual publishing | https://github.com/pixelfed/pixelfed |
| PeerTube | Federated video hosting | ActivityPub; video API | https://github.com/Chocobozzz/PeerTube |
| Lemmy | Federated link/community discussion | ActivityPub | https://github.com/LemmyNet/lemmy |
| Friendica | Federated social aggregator | ActivityPub and connectors | https://github.com/friendica/friendica |
| Misskey | Federated social platform | ActivityPub-compatible ecosystem | https://github.com/misskey-dev/misskey |
| Akkoma | Lightweight federated microblogging | ActivityPub | https://akkoma.dev/AkkomaGang/akkoma |
| GoToSocial | Lightweight ActivityPub server | ActivityPub | https://github.com/superseriousbusiness/gotosocial |
| Funkwhale | Federated audio sharing | ActivityPub | https://dev.funkwhale.audio/funkwhale |
| Mobilizon | Federated event coordination | ActivityPub | https://framagit.org/framasoft/mobilizon |
| Discourse | Community discussion/forum | REST API and plugins | https://github.com/discourse/discourse |
| WordPress | Open publishing CMS | REST API, plugins, ActivityPub plugin ecosystem | https://github.com/WordPress/wordpress-develop |
| Ghost | Open publishing/newsletters | Admin/Content APIs | https://github.com/TryGhost/Ghost |

## 3. Social publishing / scheduling products

| Product | Model | Practical evaluation |
|---|---|---|
| Upload-Post | Hosted API + ChatGPT connector | Broad multi-network API, profile-based account management |
| Mixpost Lite / Pro | Self-hosted open-source + paid editions | Local control; network support differs by edition |
| Postiz | Open-source social scheduler | Self-hosted and integrations; verify current platform scopes |
| Mixpost | Open-source social media management | Calendar, publishing, media library, self-hosting |
| Postiz | GitHub project | https://github.com/gitroomhq/postiz-app |
| Mixpost | GitHub project | https://github.com/inovector/mixpost |
| Postiz docs | Product/API reference | https://postiz.com/ |
| Buffer | Hosted scheduler | Simplicity and supported-channel workflow |
| Hootsuite | Enterprise social management | Governance, listening and team workflows |
| Sprout Social | Enterprise social suite | Analytics, inbox and reporting |
| Later | Visual content planner | Creator/visual calendar workflows |
| Metricool | Analytics + scheduling | Reporting and cross-channel metrics |
| Publer | Multi-network scheduler | Queue and content reuse |
| SocialBee | Content categories and scheduling | Evergreen content workflows |
| Fedica | Social analytics and publishing | Cross-network analytics |
| Typefully | Writing and scheduling | Text-first publishing |
| Ayrshare | Developer API | Embedded social publishing for applications |
| Late | Developer-first social API | Multi-platform publishing abstraction |

Vendor feature claims, pricing and plan restrictions change frequently. Revalidate before procurement.

## 4. Automation and orchestration layer

| Tool | Role | EKTA use |
|---|---|---|
| n8n | Self-hostable workflow automation | Cross-platform orchestration and scheduled ingestion |
| Activepieces | Open-source automation | Lightweight workflow integrations |
| Node-RED | Event-driven flow programming | Local device and webhook integration |
| Windmill | Scripts and workflows | Internal operations and API jobs |
| Huginn | Self-hosted agents | Monitoring and event triggers |
| Kestra | Declarative orchestration | Durable pipelines |
| Temporal | Durable execution engine | Long-running publishing/ingestion jobs |
| Apache Airflow | Batch workflow orchestration | Analytics and scheduled ETL |

## 5. Standards and protocols

- ActivityPub: federation and server-to-server social interaction.
- AT Protocol: account portability, repository-based records and lexicon-defined APIs.
- OAuth 2.0: delegated authorization.
- OpenID Connect: identity layer where supported.
- Webhooks: event-driven delivery; requires signature and replay protection.
- RSS / Atom: public content syndication.
- oEmbed: embed metadata for supported public resources; not a universal media download API.
- REST / GraphQL: provider-specific application interfaces.
- MCP: AI tool interoperability; it does not grant provider permissions by itself.

## 6. Selection criteria for EKTA

Evaluate each platform by:
1. official API maturity and terms;
2. OAuth scopes and app review;
3. read/write parity;
4. media and audio licensing;
5. pagination, rate limits and webhooks;
6. account portability and federation;
7. self-hosting and local-first support;
8. data export and deletion;
9. commercial relevance in target markets;
10. maintenance activity, license and security posture.

## 7. Priority candidates

- P0: Instagram, YouTube, TikTok, Threads, Facebook, LinkedIn, Pinterest, X, Bluesky, Telegram.
- P1: Mastodon, Pixelfed, PeerTube, Lemmy, Discord, WhatsApp Business, WordPress, Twitch.
- P2: Friendica, Misskey, Akkoma, GoToSocial, Funkwhale, Mobilizon, Discourse, Ghost, SoundCloud/Bandcamp/Audius (API and licensing assessment required).

Priorities are proposed for EKTA; they are not Upload-Post support guarantees.
