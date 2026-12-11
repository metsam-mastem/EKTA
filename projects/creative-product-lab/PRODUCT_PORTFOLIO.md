# CPL — Product Portfolio and Prioritization

**Version:** 0.1.0  
**Status:** PROPOSED — hypotheses only

## 1. Portfolio strategy

Use a service-first, product-led sequence. Services create near-term revenue opportunities and expose repeated customer problems; productization follows only when the same requirement appears often enough to justify a standard design.

Priority is based on low initial capital, use of stated skills, time to a demonstrable sample, safety/manageability, repeatability and access to identifiable buyers. No numerical score is assigned before customer and cost evidence exists.

## 2. Candidate portfolio

| Priority | Candidate | Initial customer | First sellable form | Revenue path | Main validation risk |
|---|---|---|---|---|---|
| P0 | Engineering and fabrication services | Makers, small businesses, local workshops | Paid diagnostics, firmware, sensor integration, small custom builds | Project fee / hourly or milestone fee | Scope creep and underpriced labor |
| P1 | Papier-mâché smart art light | Home decor buyers, cafes, studios, gift shops | One low-voltage USB-powered lamp with replaceable electronics module | Custom unit, then small batch | Heat, finish durability, buyer preference, electrical compliance |
| P1 | Custom papier-mâché decor | Interior designers, shops, event producers | Made-to-order sculptures, display objects and wall pieces | Commission / batch order | Labor time, shipping damage, finish repeatability |
| P2 | Smart planter monitor | Plant shops, hobby growers, homes | Soil-moisture and ambient-condition monitor; alert-only first | Kit / installation / support | Sensor drift, corrosion, water ingress |
| P2 | Local environmental monitor | Small workshops, studios, greenhouses | Temperature/humidity/air-quality logging node | Device + setup + optional maintenance | Sensor calibration, data usefulness, enclosure |
| P2 | NFC/QR interactive art object | Galleries, events, retail displays | Passive tag or QR-linked artwork with optional low-power lighting | Custom object / installation | Content maintenance and connectivity assumptions |
| P3 | Electronics test accessories | Repairers, educators, makers | Narrow-purpose continuity/component test fixture | Hardware kit / documentation | Accuracy, calibration and support burden |
| P3 | Modular decorative acoustic panel | Studios, cafes, interior contractors | Decorative panel sample with measured acoustic claim only after testing | Design + batch installation | Acoustic performance, fire/building requirements |

P0 is a service category, not a product. P1/P2/P3 are proposed product exploration priorities, not validated rankings.

## 3. Product-service entry offers

Start with tightly bounded offers that can be quoted before material purchase:

- Electronics fault diagnosis and repair assessment.
- Microcontroller firmware setup and sensor integration.
- Small automation proof-of-concept and installation plan.
- Custom low-voltage LED and interactive object prototype.
- Papier-mâché custom decor, display and event props.
- Enclosure, wiring, assembly and documentation for a customer-owned prototype.
- BOM review, sourcing alternatives and prototype build support.

Each offer needs a written scope, exclusions, estimate, delivery date, customer-supplied items, acceptance test and change-control rule.

## 4. Selection method

For each candidate, collect evidence for:

1. Problem frequency and severity.
2. Named buyer and purchasing authority.
3. Existing workaround and its cost.
4. Access to at least five reachable prospective buyers.
5. Sample build time and repeatability.
6. BOM availability and supplier alternatives.
7. Safety, compliance and product-liability exposure.
8. Contribution margin after labor, waste, fees and warranty.
9. Shipping, installation and support burden.
10. Potential for standard variants and repeat purchase.

Do not convert missing evidence into a positive score. Use UNKNOWN, NOT RUN or BLOCKED.

## 5. Product family architecture

Prefer a common internal architecture where technically justified:

- **Material shell:** replaceable papier-mâché or other craft enclosure.
- **Electronics core:** removable, documented low-voltage module.
- **Power interface:** external supply with suitable rating and protection.
- **Control interface:** physical switch or touch input only after electrical design review.
- **Firmware:** versioned configuration, safe default state and clear reset behavior.
- **Documentation:** BOM, assembly steps, test record, care instructions and repair path.

The shell and electronics must be independently serviceable. Do not permanently embed electronics in a way that prevents inspection, repair or safe disposal.

## 6. Stop / pivot conditions

Stop or redesign a candidate when:
- no reachable buyer confirms the problem after the planned discovery sample;
- the price accepted by buyers does not cover fully loaded variable cost;
- material or finish performance is inconsistent;
- safety or compliance cannot be addressed within available resources;
- the product requires unapproved capital expenditure;
- support and customization make delivery uneconomic.
