# AI Avatar Capability Matrix for EKTA

| Capability | Plugin evidence | EKTA implementation / owner | State |
|---|---|---|---|
| Service availability | Three availability flags | Connector integration boundary | CONFIRMED |
| Avatar prompt generation | Typed input; main/negative prompts; up to six variations; tips | CPU prompt compiler; JARYAN | IMPLEMENTED prototype |
| Partner handoff link | `idea` + `started_from`; returns label/link | Human-triggered handoff only | SPECIFIED |
| Video plan availability | Availability flag only; callable schema unavailable | Native subtitle planner; Media Foundry | SPECIFIED / partial |
| Profile size guide availability | Availability flag only; callable schema unavailable | Generic canvas profile resolver; ImageForge | IMPLEMENTED prototype |
| Text-to-image | Not performed by prompt tool | ComfyUI / Diffusers adapters | CANDIDATE |
| Image-to-image | Not performed by prompt tool | ComfyUI / Diffusers adapters | CANDIDATE |
| Portrait motion transfer | Not part of prompt tool | LivePortrait / AniPortrait | CANDIDATE |
| Single-image talking head | Not part of prompt tool | SadTalker / EchoMimic | CANDIDATE |
| Lip synchronization | Not part of prompt tool | MuseTalk / VideoReTalking | CANDIDATE |
| Real-time conversational avatar | Partner handoff is not an avatar runtime | OpenAvatarChat / LiveTalking | CANDIDATE |
| Speech recognition | No plugin tool exposed | whisper.cpp (existing SOURCE record) | CANDIDATE adapter |
| Text-to-speech | No plugin tool exposed | Piper (existing SOURCE record) | CANDIDATE adapter |
| Media composition | No plugin tool exposed | FFmpeg / Media Foundry | PARTIAL existing capability |
| Identity and rights gate | Prompt tool tips advise self/consenting/fictional subjects | Plugin Orchestration | SPECIFIED |

## Maturity rules

- SPECIFIED: contract or design documented.
- CANDIDATE: external engine discovered but not integrated.
- IMPLEMENTED prototype: EKTA code exists; production integration is not implied.
- VALIDATED: exact test and evidence demonstrate the behavior.
- NOT_RUN: test has not executed.
- BLOCKED: a dependency, permission or rights condition prevents progress.

A repository reference is not an integrated adapter. A prompt plan is not a generated image. A generic canvas profile is not a platform-certified upload specification.
