# AI Avatar — Observable Contract and Reverse Engineering

**Target:** ChatGPT AI Avatar plugin  
**Analysis type:** Black-box functional analysis  
**Evidence basis:** Plugin service description and exposed tool schemas  
**Source access:** No private plugin implementation or model weights available

## 1. System boundary

The observable plugin is a helper layer that computes structured prompts, video plans and platform size guides from user-supplied inputs. Its stated behavior does not fetch external information or store inputs. Actual image/video rendering is delegated to ChatGPT image tools or another image application.

## 2. Functional decomposition

### 2.1 Avatar Prompt Generator

Input contract:

| Field | Type | Constraints / domain |
|---|---|---|
| subject | string | Required; maximum 2,000 characters |
| style | enum | realistic_headshot, professional_headshot, 3d_animated, anime, comic_book, pixel_art, watercolor, clay, low_poly, fantasy_portrait, cyberpunk, flat_vector |
| use | enum | profile_picture, business_profile, gaming, streaming, social_media, video_avatar |
| mood | enum | friendly, confident, calm, playful, serious, mysterious |
| background | enum | plain_color, soft_gradient, studio, office, outdoors, city_night, fantasy_scene, transparent_look |
| colors | string | Optional; maximum 500 characters |
| variations | integer | 1–6; default 4 |

Output contract:

- normalized subject/style/use/mood/background
- aspect ratio and framing
- main prompt
- negative prompt
- zero or more labeled prompt variants (up to six)
- practical generation tips

Derived processing stages (INFERRED):
1. Input normalization and style alias matching.
2. Use-case to framing/aspect-ratio mapping.
3. Composition and visual attribute synthesis.
4. Negative constraint generation.
5. Controlled variation generation.
6. Structured response serialization.

No evidence establishes that this service runs a foundation image model. It is a prompt compiler.

### 2.2 Talking Avatar Video Planner

Observable role: convert a supplied script and presentation assumptions into a timed avatar-video plan, including caption placement and subtitle output.

Target EKTA input contract:
- script text
- language and locale
- target speech rate or duration
- speaker/avatar placement
- caption layout and safe areas
- output frame size and frame rate
- optional scene/shot segmentation

Target EKTA output contract:
- normalized script
- estimated duration and timing assumptions
- segment list with start/end times
- caption text and cue timing
- subtitle file (SRT or WebVTT)
- layout profile and render notes

The precise internal timing algorithm of the plugin is not disclosed. EKTA should calculate timing from measured or configured speech rate, then reconcile it against actual TTS/audio duration.

### 2.3 Profile Image Size Guide

Observable role: return platform upload dimensions and explain that square master assets are generally useful because many platforms apply circular crops.

A practical master profile is 1080×1080 px, with the face centered and critical content within a central safe region. Platform-specific dimensions must be maintained as versioned data, not hardcoded assumptions, because platform requirements change.

## 3. Behavioral model

```text
User brief
   |
Input validation + normalization
   |
Capability selection
   +-------------------+-------------------+
   |                   |                   |
Prompt compiler    Video planner       Size resolver
   |                   |                   |
Prompt package     Timed cues         Platform profile
   |                   |                   |
External image     TTS + avatar       ImageForge
engine             animation engine   normalization
   |                   |                   |
Generated asset / timed video / profile derivatives
   |
Evidence + human review + export
```

## 4. Reverse-engineered design principles

- Keep prompt planning separate from image inference.
- Treat style, usage, mood, background and color as typed fields rather than one opaque prompt string.
- Return a negative prompt and bounded variants to improve controllability.
- Make aspect ratio and framing explicit.
- For video, separate script segmentation, speech synthesis, audio timing, facial animation and final encoding.
- Store platform profiles as data with source URL, checked date and revision.
- Preserve user-provided source media and create derivatives in separate paths.

## 5. Known limitations and unknowns

| Area | Finding |
|---|---|
| Prompt schema | CONFIRMED from exposed interface |
| Video planning | CONFIRMED as a service category; exact algorithm not disclosed |
| Platform sizing | CONFIRMED as a service category |
| Image inference backend | NOT DISCLOSED |
| Video inference backend | NOT DISCLOSED |
| Model architecture / weights | NOT DISCLOSED |
| Training data | NOT DISCLOSED |
| Prompt persistence | Plugin description says inputs are not stored by the service |
| Commercial rights | Must be assessed per downstream model, provider and generated asset |
| Quality metrics | Not exposed as a formal evaluation contract |

## 6. EKTA compatibility mapping

Use existing `schemas/creative-studio-task.schema.json`, `schemas/creative-studio-adapter.schema.json`, `schemas/creative-studio-media-asset.schema.json`, and the JARYAN Creative Studio API contracts. New schemas should be introduced only after checking whether the existing schemas can represent the additional fields without breaking compatibility.
