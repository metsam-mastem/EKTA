# TP2040 — EKTA Integration Crosswalk

**Document ID:** EKTA-TP2040-INT-0001  
**Version:** 0.1.0  
**Status:** PROPOSED integration contract

## 1. Purpose

Prevent TP2040 from creating duplicate knowledge bases, taxonomies, registries, runtimes, project-control systems or laboratory platforms. TP2040 is a strategic synthesis and roadmap layer. Existing EKTA subsystems retain ownership of their canonical responsibilities.

## 2. Ownership and reuse

| Concern | Authority | TP2040 use | Prohibited duplication |
|---|---|---|---|
| Vendor and company technology atlas | GTCSA | Strategic capability comparison | New parallel company atlas |
| NVIDIA technical detail | NCEA | GPU/software-stack reference | Re-copying NVIDIA dossier |
| Semiconductor devices and processes | Semiconductor Atlas | Semiconductor capability dependencies | New part/device registry |
| Electronics and processor engineering | EDPA | Compute, bus, memory and processor concepts | New processor taxonomy |
| Hardware lifecycle | HES | Product engineering and hardware evidence | Parallel hardware lifecycle |
| Component identification | EID | Component sourcing and verification | Parallel component identity |
| Laboratory architecture | UEIL | Prototype and physical test path | New lab runtime or device broker |
| Scientific coverage | Scientific Engineering Atlas | Discipline and research mapping | New scientific taxonomy |
| Mathematical/computational methods | MUA and CESA | Modeling and simulation | Duplicate math object system |
| Capability operations | Engineering Enablement | Skill/capability development and workflow | Parallel capability registry |
| Evidence and validation | VES and existing evidence schemas | Claim and product verification | New evidence authority |
| Project lifecycle/control | UPDS and project-control work | Stage gates and decision records | New project management runtime |
| Knowledge graph and taxonomy | Existing EKTA core | Typed links and canonical IDs | New graph ontology or ID namespace |
| Runtime and orchestration | Existing runtime/orchestration | Future bounded integrations | New scheduler/control plane without ADR |

## 3. Project independence

ACNF and Hybrid Fabric Lab remain independent project identities. TP2040 may reference their public research concepts and separately approved interfaces. It must not absorb their roadmaps, code, assets, ownership or naming.

## 4. Integration process

1. Identify the canonical authority and its local contract.
2. Check existing schema, taxonomy, IDs, runtime and tests.
3. Define the required interface and ownership boundary.
4. Create an ADR or approved change proposal when ownership or behavior changes.
5. Add cross-references; do not copy canonical records.
6. Validate links, IDs, schemas and relevant tests.
7. Record exact evidence and unresolved gaps.

## 5. Initial mapping

The proposed heterogeneous compute product should reuse GTCSA and EDPA for architecture knowledge, Semiconductor Atlas for device records, UEIL for laboratory boundaries, HES for hardware lifecycle, existing runtime contracts for software execution, and VES for verification evidence. The actual integration design remains to be specified after product discovery.

## 6. Integration status

This crosswalk is a proposed mapping. No runtime integration, new API, device adapter, scheduler, compiler, hardware control or production workflow is implemented by this documentation package.
