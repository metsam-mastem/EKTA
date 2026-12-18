# QA and Acceptance Matrix

| Gate | Test | Acceptance |
|---|---|---|
| Unicode | cmap against approved manifest | No missing required mappings |
| Persian | HarfBuzz fa corpus | Joining, ZWNJ, marks and punctuation correct |
| Arabic | HarfBuzz ar corpus | Correct behavior for declared coverage |
| Latin | Accent and language corpus | Substitutions, kerning and accents correct |
| Bidi | Mixed RTL/LTR | Logical text behavior correct |
| OpenType | FontBakery + custom checks | No unexplained critical failures |
| Variable | Interpolation samples | No broken contours or severe spacing jumps |
| Weights | Screen and print proofs | Consistent perceived progression |
| Metrics | Cross-family specimens | Baseline and line-box behavior documented |
| Small sizes | 10–16 px UI proof | Counters, dots and marks distinguishable |
| Web | WOFF2 browser matrix | Loading, subsets and fallback verified |
| Mobile/Desktop | Android, iOS, Windows, macOS, Linux | Install and rendering verified |
| Print/PDF | Embedding and extraction | Permissions and output verified |
| License | Notice and metadata audit | All obligations met |

A test not run is NOT RUN, never PASS. Release evidence includes machine-readable reports, environment, hashes, reviewer sign-off and known limitations.
