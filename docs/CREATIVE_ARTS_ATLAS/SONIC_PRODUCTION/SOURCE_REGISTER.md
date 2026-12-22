# Sonic Production — Source Register

**Revision:** 0.1.0  
**Review date:** 2026-12-11

## Primary provider documentation

| Source | Use in this package | Evidence limitation |
|---|---|---|
| [Eleven Music overview](https://elevenlabs.io/docs/overview/capabilities/music) | Current model family, text-to-music, Audio Reference, model lifecycle and capability overview | Provider documentation; re-check at implementation time |
| [Compose Music API](https://elevenlabs.io/docs/api-reference/music/compose/) | Prompt/composition-plan request, duration bounds, model IDs and instrumental control | API contract can change; not proof that this ChatGPT plugin exposes every field |
| [Music product workflow](https://elevenlabs.io/docs/eleven-creative/products/music) | UI creation, editing, export and sharing workflow | UI features may differ by plan and rollout |
| [Music quickstart](https://elevenlabs.io/docs/eleven-api/guides/cookbooks/music/) | Detailed generation and metadata workflow | Code examples are implementation references, not an EKTA integration |
| [Audio Reference help](https://elevenlabs.io/docs/help-center/product/core-capabilities/music/what-is-audio-reference) | Reference audio constraints and intended behavior | Reference availability depends on current product/plan |

## Verified claims captured on 2026-12-11

1. Eleven Music supports natural-language music generation and structured composition workflows.
2. Official overview identifies `music_v2_5` as the most advanced model in the current family.
3. The overview states that `music_v1` is deprecated and scheduled for removal on 2027-01-31; the API compose reference lists `music_v1` as its default, so clients should explicitly select a supported current model.
4. The compose API documents prompt-based duration between 3,000 and 600,000 milliseconds.
5. Audio Reference guides style/sound characteristics; it is not a guaranteed remix or genre-transfer operation.
6. The product documentation describes section-level editing/inpainting and MP3/WAV export.

## Integration-specific observation

On 2026-12-11, a generation attempt through the connected AI Music Maker plugin was blocked before generation because the provider bridge reported an insufficient-credit preflight: current balance USD 1.00; minimum required USD 2.00. No audio artifact was returned. This is a point-in-time integration observation, not an ElevenLabs product-wide pricing statement.

## Evidence policy

- Re-check provider documentation before implementation and before commercial delivery.
- Record retrieval date and model ID in every production record.
- Distinguish provider documentation from actual plugin capability and from locally verified behavior.
- Do not infer legal permission solely from a marketing summary; inspect the applicable current Music Terms and account plan.
