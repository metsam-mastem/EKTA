# R Toolchain CI Provisioning

The Polyglot CI workflow now installs the current released R toolchain using the r-lib/actions/setup-r action pinned to commit c8f08bbf55ff133d4f0303f94278e553ff6a2986.

The R version is captured by the toolchain doctor report. This cloud CI setup is for smoke validation only; the target-device R runtime and package cache still require a separate platform-specific offline acquisition profile.
