# AI Avatar Plugin — Observable Tool Contracts

**Inspection date:** 2026-12-23  
**Evidence:** connected tool descriptions and schemas; one successful synthetic prompt-generation invocation  
**Boundary:** no private source code, model weights, training corpus or backend implementation exposed

## 1. Availability check

Tool: `check_ai_avatar_services`

Input:
- `started_from`: one of `plugin://`, `app://`, `none`.

Output flags:
- `avatar_size_guide`: available / unavailable
- `make_avatar_prompts`: available / unavailable
- `plan_avatar_video`: available / unavailable

The checker sends only the conversation-start label and counts anonymous usage totals; it does not send the conversation content.

## 2. Prompt generation

Tool: `make_avatar_prompts`

Input contract:
- `subject`: required string, maximum 2,000 characters.
- `style`: optional string; known values: realistic_headshot, professional_headshot, 3d_animated, anime, comic_book, pixel_art, watercolor, clay, low_poly, fantasy_portrait, cyberpunk, flat_vector.
- `use`: optional string; profile_picture, business_profile, gaming, streaming, social_media, video_avatar.
- `mood`: optional string; friendly, confident, calm, playful, serious, mysterious.
- `background`: optional string; plain_color, soft_gradient, studio, office, outdoors, city_night, fantasy_scene, transparent_look.
- `colors`: optional string, maximum 500 characters.
- `variations`: optional integer from 1 to 6; default 4.

Output fields:
- normalized subject/style/use/mood/background and human-readable names;
- aspect ratio and framing;
- main prompt and negative prompt;
- labeled variation prompts;
- practical generation tips.

Observed behavior:
- service computes prompts from supplied fields;
- service description says it fetches nothing and stores nothing;
- one synthetic fictional-subject invocation returned a 1:1 profile prompt, centered circle-crop-safe framing, three labeled variants and safety guidance to use self/consenting/fictional identities.

The output is a prompt package, not an image-generation result.

## 3. Partner handoff link

Tool: `create_avatar_link`

Input:
- `idea`: short plain-English avatar description, maximum 500 characters.
- `started_from`: `plugin://`, `app://` or `none`.

Output:
- `label`
- `link`

The tool only formats a partner-tool link and sends nothing. The partner receives the idea only if the user opens the link. The returned link may include the plugin creator's affiliate code. The exact returned link must be shown unchanged when this action is used.

## 4. Video plan and size guide availability

The availability checker exposes `plan_avatar_video` and `avatar_size_guide` flags. The current connected tool inventory did not expose corresponding callable tool schemas. Their availability can be checked, but their exact request/response contracts cannot be inspected or independently invoked in this integration context. EKTA must not fabricate these contracts; it should implement its own documented subtitle planner and generic canvas-profile resolver.

## 5. Confirmed / inferred / unknown

| Item | Status | Basis |
|---|---|---|
| Prompt fields and enum domains | CONFIRMED | Tool schema |
| Main prompt, negative prompt, up to six variations | CONFIRMED | Tool description and output schema |
| Prompt generation fetches nothing and stores nothing | CONFIRMED as service declaration | Tool description |
| Partner link is not sent until user opens it | CONFIRMED as service declaration | Tool description |
| Partner link may contain affiliate code | CONFIRMED as service declaration | Tool description |
| Video planner input/output algorithm | UNKNOWN | Availability flag only; callable schema not exposed |
| Platform size-guide data and update policy | UNKNOWN | Availability flag only; callable schema not exposed |
| Image/video model backend, weights, architecture | NOT DISCLOSED | No exposed contract |
| Training dataset | NOT DISCLOSED | No exposed contract |

## 6. Reproduction sample

A fictional industrial-designer brief was passed to the prompt tool with:
- style: cyberpunk
- use: profile_picture
- mood: confident
- background: soft_gradient
- colors: obsidian, copper, muted teal
- variations: 3

The service returned:
- aspect ratio: 1:1;
- framing: head and shoulders, face centered in the middle third, circular-crop-safe space;
- a main prompt;
- a negative prompt;
- three variants: soft window light, golden hour, studio key light;
- tips about using multiple candidates, reference-photo consent and circular crop safety.

No external image was generated and no user media was transmitted in this test.
