# Repository Platform — Acceptance and Test Plan

| ID | Requirement | Acceptance evidence | MVP status |
|---|---|---|---|
| RP-001 | Shell opens from repository checkout | HTTP server loads index and app module | Implemented; browser/device acceptance pending |
| RP-002 | PWA caches shell | Service worker installs and serves cached assets offline | Implemented; browser test pending |
| RP-003 | Import local folder | Selected files and relative paths stored in IndexedDB | Implemented; browser test pending |
| RP-004 | Persist across reload | IndexedDB inventory survives reload | Implemented; browser test pending |
| RP-005 | Discover independent stacks | Manifest/path classifiers list evidence paths | Implemented; classifier coverage incomplete |
| RP-006 | Public GitHub connection | Repository metadata and recursive tree fetched | Implemented; live browser test pending |
| RP-007 | Preserve canonical ownership | Platform docs explicitly delegate to existing owners | Documented |
| RP-008 | Android debug build | CI creates Capacitor Android wrapper and APK | CI build passed; debug APK artifact uploaded |
| RP-009 | Safe intake | No imported code execution or dynamic imports | Implemented by design; security review pending |
| RP-010 | Whole repository feature coverage | Every subsystem mapped to an adapter and acceptance test | NOT IMPLEMENTED |
| RP-011 | Standard ZIP intake | Stored/deflate ZIP, path traversal rejection, CRC and size/ratio limits | Implemented; browser compatibility test pending |

## Release gates

1. JavaScript syntax check and static asset path check.
2. PWA offline reload test on Chromium.
3. Import fixture with Python, Node, Rust, Android and GitHub Actions markers.
4. IndexedDB reload and quota failure behavior.
5. GitHub public API smoke test.
6. Android debug build and APK artifact inspection.
7. Accessibility, RTL/LTR, mobile layout and security review.
8. Coverage map against all canonical registries and runtime APIs.

No production, full-repository coverage or Android installation claim is permitted until its corresponding evidence exists.
