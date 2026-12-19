# SHEED-FORGE QA and Security

**Document ID:** EKTA-SF-QA-0001  
**Status:** PROPOSED

## Geometry QA gates
1. **Input:** schema, parameter ranges, units, file type, size and path containment.
2. **Kernel:** model validity, solid count, null/empty geometry and operation errors.
3. **Topology:** manifoldness, watertightness, self-intersection and degenerate faces where applicable.
4. **Dimensions:** bounding box, critical feature dimensions and tolerance bands.
5. **Export:** file exists, non-zero size, format signature and successful re-import where supported.
6. **Manufacturing:** minimum wall thickness, unsupported overhangs, clearance, bed envelope and process-specific constraints.
7. **Packaging:** expected files, hashes, report and preview are present.

A successful export is not proof of printability, dimensional accuracy, material suitability or mechanical strength.

## Relief closure defect
A heightfield surface alone is not a printable solid. A valid relief requires a top surface, bottom plane, side walls, consistent face winding and welded boundary topology. `fix_normals()` cannot close an open surface by itself. Watertightness must be tested after export as well as before packaging.

## Security controls
- Deny-by-default permissions and least-privilege GitHub token.
- Never expose PAT/API keys in Pages, manifests, artifacts or logs.
- Do not execute user-supplied scripts in a runner that holds write credentials.
- Use isolated job workspaces and restrict filesystem paths.
- Enforce CPU, memory, wall-time, input-size and triangle-count limits.
- Pin dependencies/actions to reviewed versions or immutable commit SHAs before production.
- Separate untrusted build jobs from privileged release jobs.
- Validate archives against path traversal and decompression-bomb risks.
- Record SHA-256 for inputs, outputs, manifests and reports.
- Require explicit approval for release publication and other irreversible actions.

## Result labels
PASS = check executed and passed. FAIL = executed and failed. NOT RUN = not executed. BLOCKED = prerequisite prevented execution. UNKNOWN must not be interpreted as PASS.
