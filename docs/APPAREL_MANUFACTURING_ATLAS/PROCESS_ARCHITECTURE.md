# Apparel Manufacturing Process Architecture
## معماری جریان تولید پوشاک

## End-to-end flow
`Customer brief → Product requirements → Design → Tech pack → Material sourcing → Pattern & grading → Prototype → Fit review → Costing → Pre-production approval → Production order → Material issue → Spreading/marker → Cutting → Decoration (route-dependent) → Sewing/assembly → Finishing → Inspection → Packing → Dispatch → Returns/feedback`

## Routing is product-dependent
**Route A — sublimated cut-and-sew polyester sportswear**
1. Approve artwork and pattern revision.
2. Nest pattern panels and print transfer paper.
3. Transfer dye to compatible polyester textile under controlled heat/pressure/time.
4. Verify colour, registration and panel identity.
5. Cut printed panels and maintain bundle traceability.
6. Sew, finish, inspect and pack.

**Route B — finished-garment DTF/DTG/HTV**
1. Confirm garment fibre blend, colour, construction and heat tolerance.
2. Validate artwork, size, placement and transfer/ink compatibility.
3. Prepare garment or transfer according to the qualified process.
4. Apply under controlled temperature, pressure and dwell time.
5. Cure/post-process as required by the ink/adhesive system.
6. Test adhesion, hand feel, stretch and wash performance.

**Route C — screen print**
1. Confirm artwork separation, substrate, ink system and run size.
2. Prepare screens, mesh, stencil and registration.
3. Set ink deposit, squeegee parameters and flash/cure profile.
4. Run first-off approval and production checks.
5. Cure according to ink specification and verify durability.

**Route D — embroidery**
1. Digitize artwork and define stitch type/density.
2. Select backing, thread and needle for fabric.
3. Test sew-out and inspect puckering, distortion and readability.
4. Approve placement and run batch.
5. Inspect and remove backing/loose threads as specified.

## Production-control objects
- Customer order and immutable revision.
- Product/SKU and approved tech pack.
- BOM and material lots.
- Pattern, marker and artwork revision.
- Routing and work-centre sequence.
- Work order, operation and quantity.
- First-article/first-off approval.
- In-process and final inspection records.
- Nonconformance, rework and scrap records.
- Packaging, shipment and delivery evidence.

## Capacity model
Capacity must be calculated per bottleneck work centre, not by adding machine nameplate speeds. Model setup/changeover, operator skill, uptime, batch size, queue, rework, yield and planned maintenance. Separate theoretical capacity, demonstrated capacity and committed capacity.

## Traceability
Maintain forward and backward traceability from customer order to garment batch, fabric lot, trim lot, print job, artwork revision, machine/work centre, operator/shift where appropriate, QC results and shipment. Use a shared order ID but separate work orders and cost ledgers for apparel and print units.

## Change control
A change to fabric, ink, transfer film, thread, needle, artwork, pattern, machine settings or care label can affect quality. Use revision control and re-approval proportionate to risk; never silently substitute materials.
