# GPCA Research and Acquisition Plan

## Research protocol

For each candidate, inspect in this order: official home/about page; official documentation; API specification; terms of service; privacy policy; license or content policy; security/authentication guidance; status/changelog; community governance; independent corroboration where material.

Capture the exact page URL, page title, publisher, access date, relevant section, revision/version when exposed, claim supported, limitations and review status. Record negative findings such as no public API or no documented export.

## Research work packages

| WP | Domain | First-pass candidates | Required outputs |
|---|---|---|---|
| WP-01 | Code hosting | GitHub, GitLab, Codeberg, SourceHut | API, forge model, auth, limits, export |
| WP-02 | Forge infrastructure | Forgejo, Gitea | self-hosting, federation, admin model |
| WP-03 | Developer communities | Stack Overflow, DEV, Lobsters, Discourse | community structure, moderation, API |
| WP-04 | AI/ML | Hugging Face, Kaggle, OpenML | model/data metadata, terms, API, competitions |
| WP-05 | Research | arXiv, OpenReview, Zenodo, OSF | metadata, licenses, persistent identifiers |
| WP-06 | Cybersecurity | HTB, TryHackMe, OWASP, PortSwigger Academy | lab access, learning paths, rules |
| WP-07 | Vulnerability disclosure | HackerOne, Bugcrowd, Intigriti | program scope, eligibility, disclosure rules |
| WP-08 | CTF | CTFtime, picoCTF | event feeds, team data, scoring |
| WP-09 | Hardware | Hackaday, Hackster, Arduino Project Hub | project records, APIs, licensing |
| WP-10 | Open hardware | OSHWA, Open Hardware Summit | certification, community, standards |
| WP-11 | Robotics | ROS, Open Robotics | packages, governance, distributions |
| WP-12 | CAD/3D | FreeCAD, GrabCAD, Printables, Thingiverse | model licenses, APIs, downloads |
| WP-13 | Creative | Blender, Godot, creative forums | add-ons, asset licensing, community |
| WP-14 | Startup/product | Product Hunt, Indie Hackers, YC, Devpost | launch data, events, access constraints |
| WP-15 | Work/funding | Upwork, Contra, Wellfound, Open Collective | eligibility, fees, API, payout constraints |
| WP-16 | Community infrastructure | Discourse, Matrix, Zulip, Discord, Reddit | API, federation, moderation, privacy |

## Coverage controls

A research batch is not complete because it contains a large number of URLs. Coverage is measured by domain coverage, source quality, field completeness, freshness, license review and unresolved claims. Publish a coverage report with denominator, inclusion criteria and exclusions.

## Discovery query strategy

Use official organization directories, ecosystem maps, standards bodies, conference proceedings, package registries, public API catalogs and community-maintained indexes. Search results are discovery leads only; promote records after primary-source review.

## Deliverable stages

1. DISCOVERED: identity and candidate URL recorded.
2. PRIMARY_SOURCE_REVIEWED: official source inspected and relevant claims extracted.
3. REPRODUCED: public endpoint or documented workflow exercised with a recorded method.
4. INDEPENDENTLY_VALIDATED: critical facts corroborated by an independent source or repeatable test.

No stage is implied by inclusion in a seed catalog.
