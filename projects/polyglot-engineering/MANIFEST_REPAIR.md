# Acquisition Manifest Correction

The first full acquisition produced all 29 documentation snapshots and 17 pinned source archives, but the documentation acquisition manifest ended with a literal backslash-n sequence and was therefore not valid JSON.

The acquisition writer has been corrected to append a real newline. A regression test now parses the generated manifest as JSON. The previously acquired archive remains separately available with a repairable manifest; the next validation run tests the corrected writer without repeating bulk downloads.
