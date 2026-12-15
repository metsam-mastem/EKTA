# Digital Texture and Material Pipelines

## 1. Asset classes

- Base-color/albedo: color reflectance representation; clarify whether baked lighting is present.
- Roughness: microsurface scattering parameter; convention and color-space handling must be explicit.
- Metallic/metalness: material classification workflow used by a shader; not a universal physical measurement.
- Normal map: encoded normal direction; tangent/object space and channel convention matter.
- Bump map: scalar height-derived perturbation, not a geometric mesh.
- Height/displacement: scalar field that may drive actual geometry displacement.
- Ambient occlusion: approximation/baked accessibility term; not a substitute for physically correct global illumination.
- Opacity/transmission/emission: additional optical channels with pipeline-specific semantics.

## 2. Acquisition and synthesis

Sources include calibrated photography, macro photography, photogrammetry, structured-light scanning, profilometry, microscopy, procedural synthesis and hand-authored illustration. Record whether assets are measured, reconstructed, painted, generated or hybrid. Preserve raw capture and processing provenance.

## 3. Procedural construction

Common operators include coordinate transforms, mapping, tiling, gradients, value/noise fields, Voronoi/cellular patterns, wave functions, thresholding, blending, warping, vector displacement and parameterized masks. Expose meaningful parameters and deterministic seeds where reproducibility matters.

## 4. PBR and interchange

A digital material package should include material identity/revision; intended renderer/engine and supported version; map names, dimensions, bit depth, channel packing and color-space metadata; UV/tile scale, texel density and physical scale; normal-map convention and tangent basis; shader parameters and units where meaningful; source/license/attribution and modification history; preview scene, validation screenshots and known limitations.

PBR parameter conventions vary between renderers. Do not assume a material is portable merely because its maps have familiar names. Prefer documented interchange specifications and test target applications.

## 5. Image quality and technical controls

Check seamless boundaries, resolution, compression artifacts, color management, channel correctness, mipmapping, anisotropic filtering, texture stretching, aliasing, scale consistency, UV seams, normal orientation and shader response. Avoid upscaling a low-resolution source and describing the result as new physical detail.

## 6. Open formats and tools to investigate

MaterialX for material/shader interchange; OpenUSD for scene and asset interchange; glTF material conventions for real-time delivery; OpenColorIO for color management; Blender for procedural materials and baking; OpenImageIO for image processing and metadata. These are candidate tools/specifications for evaluation, not a claim that EKTA currently integrates them.
