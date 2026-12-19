# SHEED-FORGE Source Register

| Source | Type | Use | Authority / caveat |
|---|---|---|---|
| [build123d docs](https://build123d.readthedocs.io/) | Official documentation | Parametric CAD engine; STEP/STL export | Version-specific behavior must be checked |
| [build123d import/export guide](https://build123d.readthedocs.io/en/stable/how_to/import_export.html) | Official documentation | STEP exact-geometry and STL mesh export semantics | STL does not retain units; units must be recorded externally |
| [build123d export API](https://build123d.readthedocs.io/en/stable/reference/import_export.html) | Official API reference | Export function signatures and tolerances | Validate against pinned runtime version |
| [OpenSCAD documentation](https://openscad.org/documentation.html) | Official documentation | CSG engine candidate | CLI and format support must be verified per version |
| [trimesh documentation](https://trimesh.org/) | Official documentation | Mesh analysis and export | Not a B-Rep CAD kernel |
| [Blender manual](https://docs.blender.org/manual/en/latest/) | Official documentation | Mesh processing and headless rendering | Resource needs vary by operation |
| [GitHub Actions docs](https://docs.github.com/actions) | Official documentation | Cloud job execution | Runner quotas, retention and permissions vary |
| [inference shell introduction](https://inference.sh/docs/getting-started/introduction) | Official platform docs | Optional AI orchestration provider | External dependency; product changes over time |
| [inference shell API overview](https://inference.sh/docs/api/overview) | Official platform docs | SDK/API adapter | Current documented SDKs include Python, JS/TS and Swift |
| [inference shell Agents REST](https://inference.sh/docs/api/rest/agents) | Official platform docs | Agent integration | Check request/response contract before implementation |
| [Belt CLI setup](https://inference.sh/docs/extend/cli-setup) | Official platform docs | CLI integration and CI usage | Credential handling and supported OS must be checked |
| [Belt CLI](https://inference.sh/belt) | Official product page | Skills, apps, MCP and terminal interface | Do not assume all commands work on Android/Termux |
| [Skills interoperability](https://inference.sh/docs/skills/other-agents) | Official platform docs | Reusable skills and cross-agent portability | Follow Agent Skills format and current docs |
| Hth.pdf (user-supplied) | User source | H2H architecture and inference shell capability inventory | Secondary synthesis; verify product claims against official docs |
