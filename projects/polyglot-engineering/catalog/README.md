# Source Catalog

sources.json is a curated discovery and acquisition catalog, not a complete package inventory. It records official documentation, source repositories, license identifiers and toolchain-specific offline strategies for five languages and selected interoperability libraries/frameworks.

## Direct official entry points

| Language | Compiler / interpreter downloads | Language reference | Package manager |
|---|---|---|---|
| Rust | https://rustup.rs/ · https://static.rust-lang.org/ | https://doc.rust-lang.org/reference/ | https://doc.rust-lang.org/cargo/ |
| Go | https://go.dev/dl/ | https://go.dev/ref/spec | https://go.dev/ref/mod |
| R | https://cran.r-project.org/ | https://cran.r-project.org/doc/manuals/r-release/R-lang.html | https://rstudio.github.io/renv/ |
| Python | https://www.python.org/downloads/ | https://docs.python.org/3/reference/ | https://pip.pypa.io/en/stable/ · https://docs.astral.sh/uv/ |
| PHP | https://www.php.net/downloads.php | https://www.php.net/manual/en/langref.php | https://getcomposer.org/ |

## Download constraints

The documentation acquisition profile downloads selected official landing/manual pages. It does not recursively mirror entire websites. Compiler installers and library release archives are not seeded as binary downloads because they require an exact OS/architecture, immutable version, upstream checksum/signature and license review. Add such artifacts to the catalog only after those fields have been verified.
