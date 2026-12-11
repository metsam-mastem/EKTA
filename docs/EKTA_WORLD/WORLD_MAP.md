# EKTA World — Map and Region Registry
**Document ID:** EKTA-WORLD-MAP-0001  
**Status:** IMPLEMENTED — v0.1 presentation map  
**Manifest:** `runtime/web/world-manifest.json`

| Region ID | Display name | Existing destination | Maturity |
|---|---|---|---|
| nexus | Nexus Plaza | `/` and existing overview APIs | IMPLEMENTED |
| library | Knowledge Library | existing atlas/search APIs | IMPLEMENTED |
| engineering | Engineering District | taxonomy and search APIs | IMPLEMENTED |
| electronics | Electronics Lab | `/embedded` | IMPLEMENTED |
| observatory | Research Observatory | `/workspace` entry; dedicated research UX proposed | PROPOSED |
| graph | Graph Nexus | existing graph API | IMPLEMENTED; dedicated visual graph view not claimed |
| decision | Decision Hall | `/workspace` entry | PROPOSED |
| studio | EKTA Studio | `/workspace` entry | PROPOSED |
| agents | Agent Quarter | `/workspace` entry; no autonomous execution | PROPOSED |
| factory | Execution Factory | `/workspace` entry; orchestration remains bounded | PARTIAL |
| archive | Archive Vault | `/workspace` and Git-native repository | IMPLEMENTED |
| creative | Creative District | `/workspace` entry | PROPOSED |

The world map is a user-experience projection. Coordinates are map coordinates only, not UMSF physical coordinates, engineering geometry, or canonical entity identifiers. The world does not mint concept IDs.
