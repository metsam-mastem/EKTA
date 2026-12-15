# دفتر تصمیم‌ها و پیوستگی مکالمه — PowerBox P30

**Purpose:** حفظ تصمیم‌ها و قیود پروژه از مکالمه تا مخزن canonical.  
**Note:** این فایل خلاصه ساختاریافته تصمیم‌هاست، نه transcript لفظ‌به‌لفظ مکالمه.

## D-001 — تبدیل ظرف غذا به ایستگاه شارژ
- **Origin:** گفت‌وگوی کاربر همراه عکس ظرف و بردهای الکترونیکی.
- **Decision:** استفاده از ظرف موجود به‌عنوان محفظه فوقانی یک Portable Mobile Charging Station.
- **Status:** ACCEPTED AS PRODUCT DIRECTION.
- **Constraint:** طراحی باید محصولی، قابل تعمیر و توسعه‌پذیر باشد؛ نه پاوربانک ساده داخل جعبه.

## D-002 — قابلیت‌ها
- **Origin:** انتخاب صریح کاربر.
- **Required:** USB-C PD، USB-A، نمایشگر دیجیتال، چراغ اضطراری، محفظه کابل/ابزار، شارژ بی‌سیم، پنل خورشیدی، باتری قابل تعویض.
- **Capacity target:** 20–30 Ah.
- **Industrial style:** professional industrial design.
- **Status:** REQUIREMENTS RECORDED.

## D-003 — ظرف و ابعاد
- **User measurement:** internal length 300 mm, width 220 mm, depth 70 mm.
- **Battery base:** separate lower base explicitly permitted.
- **Decision:** separate electronics pod and lower battery pod.
- **Status:** USER-MEASURED / MECHANICAL ARCHITECTURE PROPOSED.
- **Uncertainty:** external dimensions, wall thickness, corner radii, latch/hinge locations and material not measured in repository evidence.

## D-004 — Battery chemistry candidate
- **Engineering proposal:** 4S LiFePO4, 12.8V nominal.
- **Energy calculation:** 20Ah × 12.8V = 256Wh; 30Ah × 12.8V = 384Wh.
- **Status:** PROPOSED; no battery model selected.
- **Important:** Ah rating without voltage is incomplete. 20Ah and 30Ah are separate cartridge variants until a selected pack proves fit.

## D-005 — Mechanical envelope
- **Proposed:** inner tray 286 × 206 mm; 7 mm nominal clearance from the measured inner plan dimensions.
- **Proposed only:** lower battery base 310 × 230 × 110 mm; exact size depends on external tub geometry and selected battery.
- **Status:** NOT RELEASED FOR FABRICATION.

## D-006 — Power targets
- USB-C PD target up to 100W.
- USB-A target up to 18W.
- Qi target up to 15W.
- LED target 3–5W.
- **Status:** TARGETS ONLY; no module or thermal validation.
- Simultaneous output power requires a defined power budget and load-shedding policy.

## D-007 — Safety and evidence policy
- Use a traceable commercial LiFePO4 pack with documented BMS; no loose-cell pack construction in this phase.
- Main fuse close to battery positive; fuse/wire/connector ratings must be engineered from selected parts.
- No hot-swap in Rev 0.2.
- Solar panel must use compatible MPPT/charger; never direct-connect PV to battery.
- Qi transmitter requires FOD and thermal safeguards.
- Unrun tests remain NOT RUN.

## Conversation-derived artifacts and image provenance
- User-supplied reference photograph: original container and small circuit boards, received in the conversation. Binary not committed in this PR; exact source binary hash/path must be recorded after a supported upload path exists.
- Assistant-generated concept image: initial concept visualization. Derivative only; not a dimensionally accurate engineering drawing.
- Assistant-generated engineering infographic: visual communication derivative. Not a source of dimensions, component identity, safety or validated layout.
- Text design work: mechanical/electrical/BOM/verification proposals in this directory preserve the substance of the conversation, with corrections and explicit uncertainty labels.
- Full verbatim chat export was not available through the GitHub connector. This file is a decision digest, not a claim that the full chat archive has been ingested.

## Corrections to earlier conversational sketches
1. The earlier 286×206 tray and 310×230×110 base were proposed envelopes, not measured manufacturing dimensions.
2. The earlier battery envelope 190×175×85 was a placeholder, not a selected pack.
3. The earlier 100W + 18W + 15W output values were targets, not simultaneous guaranteed ratings.
4. A 70mm-deep food container is not assumed to contain the battery cartridge.
5. A generic Qi module is not assumed safe without FOD and thermal evidence.
