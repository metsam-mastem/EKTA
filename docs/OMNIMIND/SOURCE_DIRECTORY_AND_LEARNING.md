# OMNIMIND — Source Directory and Unknown-Skill Learning Queue

**Document ID:** EKTA-OMNI-SOURCES-0001  
**Version:** 0.1.0  
**Status:** CURATED DISCOVERY DIRECTORY; NO AUTOMATIC APPROVAL OR BULK DOWNLOAD

This directory is a starting point for discovering authoritative sources. A URL is not proof that a package was downloaded, licensed, secure, compatible or tested. Every acquisition must pass SOURCE policy and use an immutable version/revision where possible.

## 1. Platform-native package and deployment authorities

| Domain | Official source | Use |
|---|---|---|
| Windows Package Manager | https://github.com/microsoft/winget-cli | Windows package discovery/install/update |
| WinGet documentation | https://learn.microsoft.com/windows/package-manager/winget/ | Manifest, install, upgrade, export/import and configuration guidance |
| Microsoft 365 Apps deployment | https://learn.microsoft.com/microsoft-365-apps/deploy/overview-office-deployment-tool | Office Deployment Tool and configuration-based deployment |
| Microsoft deployment toolkit references | https://learn.microsoft.com/windows/deployment/ | Windows deployment and servicing |
| macOS package management | https://brew.sh/ and https://docs.brew.sh/ | Homebrew formulae/casks and automation |
| Debian packages | https://packages.debian.org/ and https://wiki.debian.org/Apt | APT package metadata and installation |
| Ubuntu packages | https://packages.ubuntu.com/ | Ubuntu package catalog |
| Fedora packages | https://packages.fedoraproject.org/ | DNF/RPM package catalog |
| Arch packages | https://archlinux.org/packages/ | Pacman package catalog |
| Flatpak | https://flatpak.org/ and https://docs.flatpak.org/ | Cross-distribution desktop packages |
| Snap | https://snapcraft.io/ and https://snapcraft.io/docs | Snap packages and confinement |
| Nix | https://nixos.org/ and https://nix.dev/ | Reproducible package environments |
| AppImage | https://appimage.org/ | Portable Linux application packaging |

## 2. Installer and package-generation toolchains

| Toolchain | Official source | Intended role |
|---|---|---|
| WiX Toolset | https://wixtoolset.org/ | Windows MSI/MSIX-related installer authoring |
| Inno Setup | https://jrsoftware.org/isinfo.php | Windows installer generation |
| NSIS | https://nsis.sourceforge.io/ | Windows installer generation |
| MSIX | https://learn.microsoft.com/windows/msix/ | Windows app packaging/deployment |
| CMake | https://cmake.org/ | Cross-platform build configuration |
| Meson | https://mesonbuild.com/ | Build system |
| Ninja | https://ninja-build.org/ | Fast incremental build execution |
| Bazel | https://bazel.build/ | Reproducible, dependency-aware builds |
| Cargo | https://doc.rust-lang.org/cargo/ | Rust package/build management |
| uv | https://docs.astral.sh/uv/ | Python environments and dependency management |
| pip | https://pip.pypa.io/ | Python package installation and wheelhouse |
| npm | https://docs.npmjs.com/ | JavaScript package management |
| pnpm | https://pnpm.io/ | Efficient JavaScript package management |
| Conan | https://conan.io/ and https://docs.conan.io/ | C/C++ dependency management |
| vcpkg | https://vcpkg.io/ | C/C++ package management |

## 3. Artifact integrity, provenance and supply-chain security

| Authority | Official source | Use |
|---|---|---|
| SPDX | https://spdx.dev/ | Software license and SBOM interchange |
| CycloneDX | https://cyclonedx.org/ | SBOM and supply-chain metadata |
| Sigstore | https://www.sigstore.dev/ | Artifact signing and verification ecosystem |
| Cosign | https://docs.sigstore.dev/cosign/ | Container/artifact signing and verification |
| SLSA | https://slsa.dev/ | Build provenance and supply-chain assurance |
| in-toto | https://in-toto.io/ | Supply-chain step attestations |
| OSV | https://osv.dev/ | Vulnerability database and API |
| OSV-Scanner | https://google.github.io/osv-scanner/ | Dependency vulnerability scanning |
| OpenSSF Scorecard | https://scorecard.dev/ | Open-source project security signals |
| Reproducible Builds | https://reproducible-builds.org/ | Reproducible build methodology |

## 4. Source, release and package discovery

| Source | Official URL | Use / caution |
|---|---|---|
| GitHub Releases | https://docs.github.com/repositories/releasing-projects-on-github | Release metadata and assets; pin release/asset digest |
| GitHub REST API | https://docs.github.com/rest | Repository, release and asset discovery |
| GitHub Archive / codeload | https://codeload.github.com/ | Source archives by immutable commit; verify exact commit |
| Repology | https://repology.org/ | Cross-distribution package/version comparison; discovery signal, not authority |
| deps.dev | https://deps.dev/ | Dependency and package metadata |
| Libraries.io | https://libraries.io/ | Ecosystem discovery; verify upstream and license independently |
| OSV | https://osv.dev/ | Vulnerability and package ecosystem intelligence |
| Hugging Face Hub | https://huggingface.co/docs/hub | Model/dataset/source acquisition; separate license and access review |
| ModelScope | https://modelscope.cn/ | Model and dataset discovery; review exact artifact terms |
| OCI Distribution | https://opencontainers.org/ | Container image formats and distribution |
| ORAS | https://oras.land/ | OCI artifact transfer and storage |
| DVC | https://dvc.org/doc | Versioned large data/model workflows; backend required |

## 5. Compression and storage engines

| Tool | Official source | Intended role |
|---|---|---|
| Zstandard | https://github.com/facebook/zstd | Fast general-purpose compression |
| 7-Zip | https://www.7-zip.org/ | Multi-format archive creation/extraction |
| XZ Utils | https://tukaani.org/xz/ | High-ratio archival compression |
| LZ4 | https://lz4.org/ | Very fast compression/decompression |
| Brotli | https://github.com/google/brotli | Web/text-oriented compression |
| Restic | https://restic.net/ | Encrypted, deduplicating backups |
| BorgBackup | https://www.borgbackup.org/ | Deduplicating backup archives |
| Rclone | https://rclone.org/ | Cloud/object-store transfer and sync |
| MinIO | https://min.io/ | S3-compatible object storage; deployment/licensing must be reviewed |
| SeaweedFS | https://github.com/seaweedfs/seaweedfs | Distributed object/file storage candidate |

Compression selection must be workload-measured. Already-compressed binaries, video, model weights and archives may not shrink meaningfully. Deduplication must preserve original bytes and verify reconstructed content.

## 6. Resource gap and acquisition record template

Every unknown capability should create a gap record with:
- gap ID and owner;
- user request / intended outcome;
- missing capability class: package, source, runtime, model, data, docs, adapter, permission or hardware;
- target OS/version/architecture;
- preferred official source and alternative sources;
- exact release/version/commit;
- upstream file list and expected size;
- code/model/data/documentation licenses separately;
- checksum/signature availability;
- dependencies and dependency closure;
- offline requirements;
- security review and sandbox plan;
- acceptance tests and rollback plan;
- acquisition state and artifact location;
- learning state (INDEXED, UNDERSTOOD, PROCEDURE_DRAFTED, SANDBOX_TESTED, VERIFIED, OPERATIONAL);
- last-verified timestamp and supersession policy.

Do not turn this template into an approved acquisition manifest until each source, license and version is reviewed.

## 7. Initial high-value discovery queues

1. **Windows essentials:** WinGet CLI and official manifests, Microsoft 365 Apps deployment, runtimes, archive tools, browsers, PDF tools, graphics drivers (vendor-specific).
2. **Linux essentials:** APT/DNF/Pacman metadata, Flatpak, AppImage, Snap, firmware/driver packages with distro-specific provenance.
3. **Build toolchains:** Python, Node.js, Rust, Go, Java/.NET, C/C++, CMake, Meson, Ninja, package lock/wheelhouse tools.
4. **Server stack:** Docker/Podman, OCI tools, reverse proxies, databases, observability and backup tools.
5. **Creative stack:** Blender, Krita, GIMP, Inkscape, FFmpeg, Audacity, Ardour and their exact dependencies.
6. **AI stack:** Ollama, llama.cpp, inference runtimes, model acquisition adapters, embedding/reranking tools; weights remain separate license-gated artifacts.
7. **Security and verification:** SBOM, signatures, OSV scanning, provenance, malware scanning and sandbox runtime.
8. **Packaging and delivery:** native installers, portable formats, offline bundles, manifests, hashes and recovery.

These are discovery priorities, not claims that the listed products have already been acquired or validated.

## 8. Learning and promotion rule

A source can be indexed without being trusted. A procedure can be drafted without being executable. An execution can pass once without being production-ready.

Promotion requires source identity, exact revision, rights review, platform definition, repeatable test, evidence artifact and reviewer/approval. Failed and contradictory results remain in the history.
