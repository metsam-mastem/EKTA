# CESA — Research and Standards Register

**Status:** RESEARCHED — initial source map, not a complete literature review  
**Access baseline:** 2026-12-09

## Mathematics and numerical computing
| Source | Coverage | Review note |
|---|---|---|
| https://dlmf.nist.gov/ | NIST Digital Library of Mathematical Functions | Cite exact chapter/section |
| https://docs.scipy.org/doc/scipy/tutorial/index.html | SciPy algorithms and scientific computing | Pin package version |
| https://numpy.org/doc/stable/ | NumPy arrays and numerical operations | Separate API guarantees from performance claims |
| https://docs.jax.dev/ | JAX transformations, autodiff and accelerated arrays | Record backend and precision |
| https://www.bipm.org/en/publications/si-brochure | SI units and metrology | Normative units reference |

## Geometry, graphics and spatial data
| Source | Coverage | Review note |
|---|---|---|
| https://doc.cgal.org/latest/Manual/ | Robust computational geometry | Check package-specific licensing |
| https://www.open3d.org/docs/ | Point clouds, meshes and registration | Record version and parameters |
| https://openusd.org/release/index.html | Scene description and interchange | USD is not a solver |
| https://www.khronos.org/gltf/ | Runtime 3D asset interchange | Validate extension requirements |
| https://www.ogc.org/standards/ | Geospatial data and services | Record edition and conformance class |
| https://docs.opencv.org/ | Camera models, calibration and vision | Distinguish tutorials from API contracts |

## Physics and simulation
| Source | Coverage | Review note |
|---|---|---|
| https://www.nasa.gov/reference/systems-engineering-handbook/ | Verification, validation and engineering evidence | Apply within relevant system context |
| https://www.asme.org/codes-standards | Computational modeling and simulation V&V | Verify exact standard and edition |
| https://www.nist.gov/programs-projects/digital-twins | Digital-twin research | Research context, not a universal spec |
| https://docs.fenicsproject.org/ | FEM and PDE workflows | Record solver/discretization assumptions |
| https://mooseframework.inl.gov/ | Multiphysics simulation | Record module and release |

## Signals, radar and sensing
| Source | Coverage | Review note |
|---|---|---|
| https://www.gnuradio.org/documentation/ | SDR and signal-flow processing | Hardware support varies |
| https://pysdr.org/ | DSP and SDR foundations | Educational reference; supplement with primary sources |
| https://ieeexplore.ieee.org/ | Radar, antennas and signal processing | Capture DOI and publication metadata |
| https://www.earthdata.nasa.gov/ | Remote sensing data and methods | Preserve product/version metadata |
| https://earth.esa.int/ | SAR and Earth observation | Sensor/product-specific interpretation |

## Software and interoperability
| Source | Coverage | Review note |
|---|---|---|
| https://doc.rust-lang.org/book/ | Rust language foundations | Pin compiler edition/toolchain |
| https://docs.python.org/3/ | Python language/runtime semantics | Pin minimum supported Python |
| https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html | Vulkan graphics/compute API | Capability and extension dependent |
| https://www.w3.org/TR/webgpu/ | WebGPU programming | Runtime support varies |
| https://www.asam.net/standards/ | Automotive simulation interchange | Check access, licensing and edition |

## Source governance
For every promoted claim record source ID, organization/author, title, exact URL, publication or release version, access date, relevant section, claim supported, source class, license/rights, confidence and review status. Prefer normative standards and official API references for contracts; academic papers for methods; implementation repositories for code behavior. Label vendor claims and benchmarks as such.

Do not mirror proprietary documentation or copy code without license review. A source link alone does not verify every statement in an atlas entry.
