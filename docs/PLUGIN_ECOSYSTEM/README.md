# EKTA Plugin Ecosystem & Orchestration

**Document ID:** EKTA-PLUG-ECOSYSTEM-0001  
**Version:** 0.1.0  
**Status:** RESEARCH BASELINE / PROPOSED EXTENSION  
**Research date:** 2026-12-23  
**Canonical owner:** EKTA Plugin Orchestration  
**Related systems:** UWIA, WBR, Runtime Modes, Android Forge, UCM, Knowledge Intelligence

## Purpose

This package records ChatGPT plugin discovery, connection constraints, plugin approval candidates, and the integration contract for using ChatGPT plugins alongside EKTA's existing local-first tool ecosystem. It extends the existing Plugin Orchestration control plane; it does not create a competing registry or replace its capability, policy, workflow, and evidence contracts.

## User constraints

- Prefer plugins installable/enableable from within ChatGPT, without sending the user to a provider website.
- Prefer skill-only plugins that do not require a third-party account, API key, or separate authorization.
- Do not connect any new external account without a separate explicit user decision.
- Distinguish plugin installation from provider authentication and from local Android software installation.
- Preserve the existing EKTA architecture and all existing repository content. This package is additive.
- No plugin may execute or receive permissions merely because it appears in the catalog.

## Important product distinction

A ChatGPT **plugin** may contain skills, one or more connected apps, app templates, or a combination. Skill-only plugins can provide reusable workflow instructions without a provider account. A plugin that contains an app may still require provider authentication, workspace approval, or a separate account connection. Installing a plugin does not bypass those requirements.

Official references:
- [Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)
- [Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt)
- [Connecting and managing app accounts](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt)
- [Plugin learning documentation](https://learn.chatgpt.com/docs/plugins)

## Navigation

- [Plugin discovery register](PLUGIN_DISCOVERY_REGISTER.md)
- [Android device and hardware adaptation](ANDROID_DEVICE_ADAPTATION.md)
- [Integration with existing Plugin Orchestration](INTEGRATION_AND_GOVERNANCE.md)

## Initial findings

### Already available/connected in this ChatGPT environment

- Superpowers — connected; agentic software-development workflow skills.
- GitHub — connected; repository inspection and changes.
- OpenAI Developers — connected; OpenAI platform development guidance.
- Dropbox — connected.
- Gmail — connected.
- Google Calendar — connected.
- HeyGen — available/connected tools.
- Suno — available/connected tools.

The presence of an integration does not mean every action is authorized or that a third-party account is absent. Existing account connections must be treated as existing dependencies, not copied into a new account connection flow.

### Strong candidates for in-ChatGPT approval

- Plugin Creator — create and improve plugins from ideas and workflows.
- VillageSQL Skills — database extension and PostgreSQL-porting skills.
- Redis — database, search, caching, security, observability and agent-memory guidance.

These are proposed as the first small approval batch because their directory descriptions are skills-oriented and do not explicitly advertise a mandatory external provider login. The user must still review the installation card and any permissions/setup prompts. No account-free guarantee is inferred from the short directory description.

### Capability apps requiring a separate account/authorization check

The directory search also surfaced Linear, Atlassian, Asana, Todoist, Trello, Notion, Figma, Canva, Replit, Floot, Lovable, Vercel, Supabase, Neon, Railway, Google Drive, Box, SharePoint, Scite, Firecrawl, Magnific, fal, Runway, Higgsfield, Descript, and others.

They are useful capability candidates, but they are **not** in the account-free approval batch. Several explicitly describe account connection, workspace access, or provider authorization. They must be separately screened before any suggestion or connection.

## Operating lifecycle

DISCOVER → CLASSIFY → CHECK_AUTH → CHECK_PERMISSIONS → SUGGEST → USER_APPROVES → CONNECT → CAPABILITY_TEST → REGISTER → MONITOR → REVIEW/REVOKE

Every transition must be evidence-backed. Suggested is not installed; installed is not connected; connected is not necessarily authorized for every action.

## Status vocabulary

- DISCOVERED: found in the current plugin directory search.
- INSTALLED: directory reports installation.
- CONNECTED: connection confirmed by current account state.
- SUGGESTED: suggestion card surfaced; user action remains.
- AUTH_REQUIRED: provider account or workspace authorization required.
- AUTH_UNKNOWN: not stated by the directory description; must be checked at install time.
- SKILL_ONLY_CANDIDATE: description indicates reusable skills without a named provider app; still subject to install-time review.
- REJECTED: fails a declared constraint.
- NOT_TESTED: no capability test has been performed.

## Non-goals

This package does not install Android applications, provision cloud services, create API keys, authenticate external accounts, run arbitrary plugin code, or enable broad/full-access permissions.
