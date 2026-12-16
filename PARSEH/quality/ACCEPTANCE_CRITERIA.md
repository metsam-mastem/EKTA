# Acceptance Criteria

## Data
- Every canonical concept has immutable ID and schema version.
- Every factual definition has evidence or an explicit UNVERIFIED status.
- Every relation has a registered predicate and explicit directionality.
- All references resolve.
- Candidate intake cannot silently become accepted content.

## Application
- Core search and concept detail work without graph rendering.
- Import is atomic: invalid data cannot partially overwrite the current dataset.
- Export/import round-trip is lossless for supported schemas.
- Offline access to the core atlas works after initial installation.
- RTL and mixed-script rendering remain correct on mobile and desktop.

## Learning
- Review scheduling is deterministic for a fixed state and response.
- User review history is isolated from canonical content.
- Learning metrics explain what they measure and do not overclaim mastery.

## Governance
- All changes have a changelog and tests.
- No project path escapes the PARSEH root.
- No external integration without a versioned contract and migration test.
- No release is marked PASS without recorded verification evidence.
