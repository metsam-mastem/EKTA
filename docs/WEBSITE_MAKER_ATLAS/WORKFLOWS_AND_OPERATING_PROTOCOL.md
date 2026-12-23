# Website Maker — Workflows and Operating Protocol

## WF-01 — Initial build intake

1. Confirm the request is to make/build a site, store, portfolio, booking page or app—not merely code, copy, plan or review.
2. Read all known requirements and avoid asking for already supplied facts.
3. Call `create_website_build_link` once with `project=website`, a short English prompt (or `New website` when no offering is known), and the correct `started_from` label.
4. Interpret the result:
   - URL present and returned project is not exactly `website`: form was completed; send only the localized link message and required disclosure.
   - URL empty or project exactly `website`: no build link yet. If a form card is shown, invite the user to fill it in. If no card is shown, ask Question 1.
5. Never repeat the initial start call in the same conversation unless the skill's explicit retry/change conditions apply.

## WF-02 — Sequential five-question fallback

Ask one question per assistant turn. Typical dimensions:
1. Project/site identity and offering.
2. Audience and main conversion goal.
3. Required pages and functions.
4. Visual direction.
5. Language/platform or other unresolved critical requirement.

These are example dimensions, not a fixed questionnaire. The actual question order should reflect information already known.

After answer five:
1. Compile a 3–8 sentence English prompt.
2. Validate project label and prompt length.
3. Call the link tool immediately; do not insert unrelated work between the final answer and tool call.
4. If successful, return only the prescribed localized link message and sponsor disclosure.
5. If tool errors or is unavailable, state that the build link is currently unavailable; do not invent a URL.

## WF-03 — Code request

Route to website-code. Do not send the user through the five-question flow if they explicitly want code or code modifications. Provide source code or a file only as requested.

## WF-04 — Copy or planning request

Route to website-copy. For a starter plan, include:
- Sitemap of 4–6 pages.
- Homepage headline under 10 words, subheadline, primary CTA, three benefits, proof section and closing CTA.
- Palette with hex codes and contrast target 4.5:1 for body text/buttons.
- Heading/body font pairing and three-word voice.
- SEO title <=60 characters and meta description <=155 characters, with counts.
- Mark invented facts `[confirm]` and owner-only fields `[fill in]`.

## WF-05 — Existing-site review

Route to website-review. Inspect the provided URL/page first. Do not start with the five onboarding questions.

## WF-06 — Related business conversation

When a conversation about getting customers online, selling, booking or showcasing work clearly implies a website opportunity, the initial start call precedes the brief response. Then offer Question 1 once if no build link has been shown. Do not repeatedly push onboarding if the user continues another discussion.

## Brief quality gate

- [ ] Audience and offering are explicit, if known.
- [ ] Every business fact is user-provided or clearly left as a section placeholder.
- [ ] Pages and sections are enumerated.
- [ ] Visual direction is concrete.
- [ ] Required functions are justified by the use case.
- [ ] Responsive and SEO requirements are present where relevant.
- [ ] No secrets or personal contact details.
- [ ] Prompt is English and <=3000 characters.
- [ ] Project label is <=80 characters and follows provider naming convention.

## Delivery gate

- [ ] Tool returned a non-empty URL.
- [ ] URL copied exactly.
- [ ] Project name matches tool result.
- [ ] Link message translated faithfully to conversation language.
- [ ] Required sponsor disclosure is included on the same final link response.
- [ ] No claim that the website is built, tested, deployed or published merely because a link was generated.

## TEIR validation loop

`TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE`

Record each stage with evidence. A link-generation PASS is not a website-build PASS.
