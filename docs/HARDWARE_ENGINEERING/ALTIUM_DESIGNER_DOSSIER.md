# Altium Designer — Initial Ecosystem Dossier

**Status:** RESEARCHED (public documentation review, limited scope)  
**Date:** 2026-12-09  
**Target:** Altium Designer desktop product and Altium Developer Center

## 1. Evidence-backed overview

Altium Designer is a professional electronic design automation environment spanning schematic capture, PCB layout, libraries, design rules and manufacturing deliverables. Altium's current developer materials describe two materially different integration surfaces:

1. **Altium Designer SDK:** client-side .NET SDK for extensions hosted inside Altium Designer. Extensions are C# class libraries and can interact with schematic, PCB, project, library, BOM and application/editor objects.
2. **Altium 365 API:** server-side GraphQL API for workspace data, components, templates, designs, BOMs, events, entities, users and permissions. Availability and access depend on the applicable Altium workspace and developer access.

The SDK reference is organized into namespaces including SCH, PCB, DXP, EDP, ComponentLib and Embedded. The current published reference lists large object surfaces across schematic, PCB, system, project/design data, component libraries and embedded support. This is a significant integration opportunity, but it is not evidence that every API member is stable, documented or available in every product edition.

Altium's built-in scripting system remains documented. The official documentation describes script projects, script units, editor/debugger, menu/toolbar/hotkey execution, DelphiScript as the default language and legacy VBScript/JScript support. Altium notes that API evolution can make older script examples incompatible.

## 2. Architectural decomposition (inferred from documented surfaces)

- **Schematic domain:** sheets, symbols, pins, wires, harnesses, parameters, design objects and schematic libraries.
- **PCB domain:** boards, pads, tracks, vias, polygons, layers, layer stacks, rules, geometry, 3D data and PCB libraries.
- **Project/system domain:** projects, documents, compiled design, commands, views, notifications, server modules, version control and data management.
- **Component-library domain:** component definitions, templates, parameters and linked models.
- **Output domain:** BOM configuration, manufacturing output jobs and custom outputters.
- **Workspace/cloud domain:** Altium 365 entities and GraphQL workspace data, subject to authentication and entitlements.

This is a conceptual decomposition from official SDK documentation, not a full internal implementation map.

## 3. Candidate EKTA integration

**Recommended adapter stages:**
1. Detect installation and report product/version/edition without launching or modifying a project.
2. Read project metadata and enumerate supported native artifacts.
3. Use documented SDK extension or supported API for structured inspection.
4. Export BOM, design metadata, netlist or manufacturing outputs through supported product workflows.
5. Only later consider controlled editing through a native extension with diff, backup, explicit user approval and revision tracking.

Do not assume that arbitrary native file parsing is stable or supported. Prefer documented APIs and export formats. If an API requires a signed-in workspace or program enrollment, treat that as an explicit capability/credential boundary.

## 4. Proposed HES adapter contract

- `DISCOVER`: find installation and version.
- `INSPECT`: read project/document metadata and supported design object summaries.
- `EXPORT`: supported BOM/netlist/manufacturing outputs.
- `EDIT`: native extension only, later phase and explicit approval.
- `BUILD` / `SIMULATE`: not presumed to be Altium responsibilities; delegate only where a documented capability exists.

## 5. Licensing and operational cautions

- Do not redistribute Altium binaries, SDK assemblies, proprietary libraries, managed components or vendor data.
- Confirm SDK/API terms, developer enrollment, product edition and workspace entitlements before integration.
- Do not store Altium credentials or tokens in repository files or model context.
- Version-pin every extension against the supported Altium host/runtime.
- Keep native project files canonical for the Altium toolchain; EKTA stores traceability, manifests and approved exports.

## 6. Open questions / NOT RUN

- Exact product version and edition baseline not selected.
- No Altium installation available in this research session.
- No SDK extension compiled or executed.
- No native project fixture created or parsed.
- No API authentication or GraphQL request tested.
- No compatibility, performance or licensing review completed.
- File-format stability and batch automation limits remain UNKNOWN.

## 7. Primary sources

- Altium Designer SDK overview: https://www.altium.com/documentation/altium-developer-center/altium-designer/sdk
- Current SDK API reference: https://docs.developer.altium.com/ad-sdk-docs/
- SDK namespace reference: https://docs.developer.altium.com/ad-sdk-docs/reference/
- Altium Developer Center: https://developer.altium.com/
- Scripting documentation: https://www.altium.com/documentation/altium-designer/scripting
- Altium 365 API / Developer Center: https://developer.altium.com/

The source register records the reviewed claims and their scope.


## 8. Additional official-source findings — 2026-12-09

The current official SDK quick-start states that the Altium Designer SDK is in **Closed Beta**, available only to selected early-access customers, and requires Altium Developer Center enrollment plus an installed/licensed Altium Designer host. Therefore, the earlier statement that an SDK integration is a candidate must be qualified: a public documentation surface exists, but EKTA cannot assume general developer access or build an adapter without entitlement.

The current SDK docs explicitly describe C# class-library extensions hosted inside Altium Designer, with command, panel and document-editor entry points. The documented object surfaces include schematic editing/objects, PCB boards/rules/layers/geometry/manufacturing, project data, BOMs and component libraries. The Altium 365 GraphQL API is a distinct server-side integration surface for workspace data and requires separate access/authentication.

**Integration consequence:** prioritize a vendor-neutral project metadata contract and manual/native handoff first. Keep an SDK-backed adapter marked BLOCKED/UNKNOWN until developer access, exact host version, runtime compatibility, terms and a test fixture are available.

Primary-source additions:
- SDK closed-beta and enrollment requirement: https://www.altium.com/documentation/altium-developer-center/quick-starts/ad-sdk?version=5.0
- SDK host/editor architecture and C# extension model: https://docs.developer.altium.com/ad-sdk-docs/
- Altium Developer Center surfaces and Altium 365 API: https://developer.altium.com/
