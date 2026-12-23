# AI Avatar — Observable Contract and Reverse Engineering

**Target:** Connected ChatGPT AI Avatar plugin  
**Method:** Black-box inspection of tool descriptions, input/output schemas and one synthetic prompt-generation invocation  
**Private source / weights:** Not available

## 1. Actual exposed tool surface

### 1.1 Availability checker

`check_ai_avatar_services(started_from)` returns availability flags for:
- `avatar_size_guide`
- `make_avatar_prompts`
- `plan_avatar_video`

The only input is the source label (`plugin://`, `app://`, `none`); no conversation content is passed to the checker.

### 1.2 Prompt generation

`make_avatar_prompts` accepts:
- subject (required, max 2,000 chars);
- style (12 declared categories);
- use (6 declared categories);
- mood (6 declared categories);
- background (8 declared categories);
- colors (max 500 chars);
- variations (integer 1–6, default 4).

It returns normalized choices and human-readable names, aspect ratio, framing, main prompt, negative prompt, labeled variations and tips. The tool description states that it computes from the supplied inputs, fetches nothing and stores nothing.

### 1.3 Partner link creation

`create_avatar_link(idea, started_from)` accepts a plain-English idea (max 500 chars) and the source label. It returns a label and partner link. The service formats the link only; it sends nothing. The partner receives the idea only if the user opens the link. The URL may contain an affiliate code. The link must be shown exactly as returned when invoked.

### 1.4 Video planning and profile size guide

The availability checker advertises both services. Their callable tool schemas were not exposed in the connected tool inventory during this inspection. Their exact input/output contracts and algorithms are therefore UNKNOWN. EKTA's own video and profile utilities are separately designed and must not be presented as a clone of undocumented internals.

## 2. Observed prompt-generation behavior

A fictional industrial-designer profile brief was submitted:
- cyberpunk style;
- profile_picture use;
- confident mood;
- soft_gradient background;
- obsidian/copper/muted-teal colors;
- three variations.

The tool returned a 1:1 aspect ratio, face-centered head-and-shoulders framing with circular-crop safe space, a main prompt, a negative prompt, and three variations named Soft window light, Golden hour and Studio key light. Tips recommended generating multiple candidates, using an uploaded photo only with appropriate permission, and keeping the face within the center of the square.

No image inference occurred in this invocation.

## 3. Architectural decomposition (inference)

```text
Input brief
  -> normalization / closest-option matching
  -> use-case framing + aspect ratio
  -> style, mood, background and color composition
  -> main prompt + negative prompt
  -> controlled variation generation
  -> tips and structured response
```

The observable behavior is consistent with a prompt-planning/compiler layer. It does not establish a proprietary image model, video model or training pipeline.

## 4. Unknowns and limitations

| Area | Finding |
|---|---|
| Prompt input and output schema | CONFIRMED |
| Prompt service data-fetch behavior | Declared fetches nothing |
| Prompt service persistence behavior | Declared stores nothing |
| Partner handoff link behavior | CONFIRMED by tool description |
| Video planner algorithm | UNKNOWN |
| Platform size-guide data source / freshness | UNKNOWN |
| Image/video model backend | NOT DISCLOSED |
| Model architecture / weights | NOT DISCLOSED |
| Training data | NOT DISCLOSED |
| Partner link destination behavior after user opens it | External partner responsibility |
| Affiliate attribution in returned link | May be present |

## 5. EKTA translation

EKTA implements its own deterministic CPU-only prompt planner, generic canvas-profile resolver and estimated subtitle planner. These are native utilities, not proprietary plugin source reconstruction. Actual image/video inference remains a separate approved adapter concern.
