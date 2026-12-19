# Acquisition Execution Sequencing

This note is a non-acquisition follow-up to the explicit one-shot retry request in the preceding commit. The acquisition workflow predicates match the preceding request commit only; this commit does not request another download.

The retry run should:
- acquire all official documentation snapshots;
- acquire the 20 pinned source repositories through the existing EKTA source-fetcher;
- validate both acquisition manifests;
- upload the resulting archives and evidence as one GitHub Actions artifact.
