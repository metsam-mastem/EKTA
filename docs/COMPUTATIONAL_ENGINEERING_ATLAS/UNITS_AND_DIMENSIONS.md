# CESA — Units and Dimensional Analysis

## Contract

- SI base-dimension order: length, mass, time, electric current, thermodynamic temperature, amount of substance, luminous intensity.
- Dimension is a seven-integer exponent vector. Multiplication adds exponents; division subtracts them; integer powers scale them.
- Unit carries a symbol, dimension and positive finite scale relative to the coherent SI unit.
- Quantity stores a finite numeric value in its declared unit.
- Conversion is explicit through Quantity.to(target_unit). Addition/subtraction require compatible dimensions and convert the right operand into the left operand's unit.
- Multiplication/division derive dimensions and scales. Division by zero and non-finite results are rejected.
- Plane angle is dimension one in SI dimensional analysis, while radian and degree remain distinct named units with explicit conversion.

## Initial supported units

| Domain | Units |
|---|---|
| Length | m, mm, km |
| Mass | kg |
| Time | s, ms |
| Plane angle | rad, deg |
| Dimensionless | 1 |

This is a deliberately small kernel, not a complete units ontology. Temperature offsets (Celsius/Fahrenheit), logarithmic units (dB), affine units, uncertainty-bearing quantities and domain-specific units require separate semantics and are not silently approximated.

## Examples

Quantity(1500, UNITS["mm"]).to(UNITS["m"]) yields 1.5 m.

Quantity(10, UNITS["m"]) / Quantity(2, UNITS["s"]) has dimension L T^-1 and value 5 in the derived unit m/s.

## Integration boundary

Geometry primitives remain numeric and frame-agnostic for now. Higher-level CAD, imaging, radar and simulation APIs must accept explicit quantities and convert to a documented canonical unit at the boundary. Do not silently attach a unit to a raw Vec3.
