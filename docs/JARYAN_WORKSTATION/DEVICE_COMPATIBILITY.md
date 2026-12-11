# JARYAN Workstation — Device Compatibility Record

**Target:** Xiaomi Redmi Note 13 Pro 5G  
**Model:** `2312DRA50G`  
**Device codename:** `garnet`  
**SoC identifier observed:** `SM7435`  
**ABI:** `arm64-v8a`  
**OS build observed:** Android 16 / `OS3.0.304.0.WNRMIXM`  
**Kernel observed:** Linux 5.10.246 Android kernel  
**Bootloader state observed:** locked  
**Verified Boot state observed:** green

## Evidence boundary

These values were reported from a read-only Termux audit in the project conversation. They are an initial device profile, not a complete compatibility certification. Kernel version, RAM and CPU ABI do not prove availability of namespaces, cgroups, overlayfs, KVM, Docker or Podman.

## Compatibility matrix

| Capability | State | Evidence needed |
|---|---|---|
| ARM64 user-space tools | RESEARCHED | Package/runtime smoke tests |
| Termux user-space execution | RESEARCHED | Current Termux audit and test |
| PRoot Linux userspace | NOT RUN | Install-free capability check, then controlled test |
| Root/chroot | BLOCKED | Bootloader currently locked; no root assumption |
| OCI containers | NOT RUN | cgroups, namespaces, mounts, seccomp and runtime tests |
| KVM | NOT RUN | `/dev/kvm`, kernel config and device support |
| Custom OS boot | BLOCKED | Device-specific maintained port, boot chain and recovery evidence |
| Flash / wipe / unlock | PROHIBITED | Explicitly outside current project authorization |

## Safety rule

No unlock, wipe, partition write, recovery replacement, firmware flash or OS installation may be initiated under this product baseline. The OS track remains parallel research and non-destructive emulation/build work only.
