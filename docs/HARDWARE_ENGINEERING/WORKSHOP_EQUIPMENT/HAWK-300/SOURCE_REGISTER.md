# HAWK-300 — Source Register and Evidence Ledger

**Record date:** 2026-12-16  
**Research status:** RESEARCHED — bounded primary-source review  
**Rule:** Manufacturer specifications are vendor claims; they are not independent performance tests of HAWK-300. Standards are candidate references only; applicability must be determined for the final product and jurisdiction.

| ID | Source | Captured fact | Use in this project | Limitation |
|---|---|---|---|---|
| SRC-HAKKO-850-01 | [HAKKO FR-850 official specifications](https://www.hakko.com/english/products/hakko_fr850_spec.html) | 112 W total; 50–600 °C setting range; station 7 W; airflow 1.5–5 L/min; handpiece 105 W at 24 V; nozzle-to-ground resistance below 2 Ω and potential below 2 mV | Reference for low-power precision hot-air architecture, airflow, temperature range and ESD/bonding metrics | Vendor specifications; not a HAWK target or independent test; discontinued-status note may apply |
| SRC-HAKKO-811-01 | [HAKKO FR-811 official specifications](https://www.hakko.com/english/products/hakko_fr811_spec.html) | At 230 V: 1,200 W system consumption; 1,170 W hot-air handpiece; 50–600 °C; 5–115 L/min free-flow airflow; Type-K inputs; automatic cooling and auto power-off | Reference for higher-power professional rework architecture and airflow range | Vendor specifications; nozzle restrictions reduce free-flow airflow; not comparable as a direct performance promise |
| SRC-IEC-61010-01 | [IEC 61010-1:2010 + AMD1:2016 consolidated edition](https://webstore.iec.ch/en/publication/59769) | General safety requirements for electrical test/measurement, industrial process-control and laboratory equipment | Candidate safety reference if final product classification falls within scope | Applicability and national adoption must be confirmed by qualified compliance reviewer |
| SRC-IEC-60335-23 | [IEC 60335-2-23:2026](https://webstore.iec.ch/en/publication/70376) | Particular safety requirements for hair-care and similar appliances, including hairdryers, up to 250 V | Relevant to understanding the donor hair-dryer appliance context only | It is not automatically the governing standard for a purpose-built electronics rework tool |
| SRC-HAKKO-MANUAL | [HAKKO support/download portal](https://www.hakko.com/english/support/doc/result.php) | Official manuals and product documentation are made available by manufacturer | Use to verify operating and cooldown requirements for reference equipment | Each exact model/manual revision must be recorded before reliance |
| SRC-USER-PHOTO-01 | User-supplied Digikala listing screenshot and disassembled-product photographs in the conversation | Visual evidence of a compact purple hot-air tool, internal cylindrical metal heater chamber, motor/fan, wiring, shell and loose nozzle pieces; listing title shown as 300 W heater model 297 | Inspiration and initial visual comparison only | Screenshot is not a complete datasheet; rating, circuit, material, safety and performance claims are not independently verified |

## Evidence interpretation

1. The HAKKO FR-850 shows that a precision hot-air tool can use a relatively low total power with a low airflow range; temperature range alone does not determine rework performance.
2. The HAKKO FR-811 illustrates a much higher-power turbine-based system and explicitly notes free-flow airflow; nozzle restrictions must be considered.
3. The 300 W label on the pictured marketplace product is not proof that the user's donor hair dryer, its heater, or the proposed HAWK cartridge is 300 W.
4. The pictured internal arrangement is treated as an inspiration, not a validated construction reference.
5. The donor motor is reported by the owner as AC; exact motor technology, rating and safe control method remain unverified.
6. IEC 60335-2-23 concerns hair-care appliances. A modified tool intended for electronics repair may fall under a different product classification; do not claim compliance based on this standard.
7. IEC 61010-1 is a candidate reference only if the final product classification and use fall within its scope; it is not asserted as the governing standard for this handheld heater.

## Source acquisition and licensing

- Link to official public product pages; do not redistribute copyrighted manuals or datasheets unless license/permission permits.
- Record access date, model/edition and exact claims before changing a design decision.
- Vendor pages are not independent tests. Use measured data and calibration records for validation.
- User screenshots are conversation-supplied references; preserve provenance and do not infer missing specifications.
- Market price research is maintained separately in [the workshop market scan](../HEATER_SOLDERING_STATION_MARKET_SCAN_2026-12-16.md).

## Open research questions

- Exact donor hair-dryer model, rating label and heater/motor topology.
- Motor voltage, speed, current, insulation class, thermal limits and fan curve.
- Heater cartridge supplier, rated voltage/power, insulation system and mounting method.
- Airflow and outlet temperature measurement method and uncertainty.
- Product classification, applicable national standards and conformity obligations.
- ESD requirements for the intended PCB/component classes.
- Fume extraction requirements for solder/flux and coated-board work.
