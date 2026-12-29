# Three.js Scene Craft (r188)

Distilled from `CloudAI-X/threejs-skills` (MIT), targeting **three.js r188** (`three@0.188.0`) on `WebGLRenderer` with notes where `WebGPURenderer` differs. Tuned for reliable local/headless rendering on modest GPUs (~4 GB VRAM laptops).

## 1. Module Setup & Coordinate Discipline

- Use ES modules with an import map (`three` and `three/addons/`, **not** `three/examples/jsm/`):
  - `three` → `https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js`
  - `three/addons/` → `https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/`
  - For local offline headless renders, vendor `node_modules/three` or bundle once so Chrome never hits the network.
- Standardize **1 world unit = 1 meter**, `+Y` up, floor plane at `y = 0`. Anchor characters/props by bottom bounding box (`min.y === 0`) so feet and bases never float or sink.
- Always compute/update bounding spheres (`geometry.computeBoundingSphere()` or `object.computeBoundingSphere()`) after modifying vertex buffers, instanced transforms, or bone poses far from rest—otherwise frustum culling clips visible hero objects at screen edges.
- Use `THREE.Timer` (with `timer.connect(document)` for live preview), calling `timer.update()` once per frame before `getDelta()`/`getElapsed()`. For headless MP4 renders, bypass wall-clock delta completely and pass explicit deterministic seconds `t` into `renderAt(t)`.

## 2. Renderer, Tone Mapping & Color Space

```javascript
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: false });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2)); // cap fill rate
renderer.toneMapping = THREE.ACESFilmicToneMapping; // or AgXToneMapping / NeutralToneMapping
renderer.toneMappingExposure = 1.0;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFShadowMap; // default soft PCF
// renderer.outputColorSpace defaults to SRGBColorSpace — leave it alone
```

- Color spaces:
  - LDR albedo and emissive maps: `THREE.SRGBColorSpace`.
  - Scalar maps (normal, bump, roughness, metalness, ao, alpha): default `THREE.NoColorSpace`.
  - Manual textures assigned to glTF materials require `map.flipY = false`.
  - `color.setRGB(r, g, b)` expects **linear** 0–1 values unless `THREE.SRGBColorSpace` is passed as the 4th argument; hex/CSS colors are sRGB.

## 3. Cameras

- Set tight `near` and `far` planes (`0.1` to `100` for room/diorama scenes, not `0.001` to `100000`) to avoid depth-buffer z-fighting.
- Choose focal feel deliberately via vertical FOV on `PerspectiveCamera`: wide establishing ~50–65° (~24–35mm equiv feel), natural storytelling ~35–45°, compressed portrait/product close-up ~20–30° (~70–100mm feel).
- Update `camera.aspect = width / height; camera.updateProjectionMatrix();` on every resize or aspect swap (`16:9` vs `9:16`).
- Drive camera from an explicit rig function of `t` (position + lookAt target or quaternion slerp), never from accumulated frame deltas.

## 4. Lighting: 3-Point & HDRI (Physical Units)

| Light | Shadows | Intensity Unit | Best Use |
|---|---|---|---|
| `DirectionalLight` | yes | plain multiplier | Sun / sharp key light (shines toward `light.target`; add `light.target` to `scene` if moved) |
| `SunLight` (addon) | yes (2 cascades) | plain multiplier | Large outdoor scenes only (small rooms waste cascade resolution) |
| `HemisphereLight` | no | plain multiplier | Sky/ground ambient fill; prevents black metals when no HDRI |
| `AmbientLight` | no | plain multiplier | Minimal flat lift only; avoid washing out contrast |
| `PointLight` / `SpotLight` | yes (6 faces / cone) | candela (`decay = 2`) | Practicals/accents; useful values often 80–1000 at 5–10m distance |
| `RectAreaLight` | no | nits | Soft window/strip reflections on Standard/Physical materials (call `RectAreaLightUniformsLib.init()` once on WebGL) |

- **3-point setup starter:** strong warm key (`DirectionalLight`, shadows on, ~30–45° off camera axis and elevated), cool low fill (`HemisphereLight` or soft `RectAreaLight`, ~20–35% of key), tight back/rim (`SpotLight` or `DirectionalLight` behind subject to separate silhouette from background).
- **HDRI (IBL):** use `HDRLoader` from `three/addons/loaders/HDRLoader.js` (replaces `RGBELoader`), set `hdr.mapping = THREE.EquirectangularReflectionMapping`, assign `scene.environment = hdr`. Scale lighting with `scene.environmentIntensity` (`material.envMapIntensity` only scales a material's own `envMap`). Do **not** wrap equirect files in `PMREMGenerator`—both renderers prefilter equirect environments directly.
- Never drop `AmbientLight` + `HemisphereLight` + `scene.environment` at full strength together; lower fill intensities so shadows stay deep enough to read shape.
- **No `LightProbe` / `LightProbeGenerator`** in r188 (deprecated; lights nothing). For baked static indirect light in a box volume, use `LightProbeGridWebGL` (WebGL) or `LightProbeGrid` (WebGPU).

## 5. Shadows

- Shadows require all three switches: `renderer.shadowMap.enabled = true`, `light.castShadow = true`, and `mesh.castShadow`/`receiveShadow = true`.
- Tighten `DirectionalLight`'s shadow camera (`left/right/top/bottom`, default is only ±5 units!) and call `shadow.camera.updateProjectionMatrix()`. Outside those bounds, shadows silently vanish.
- Fix shadow acne with `shadow.normalBias = 0.02` first, then a tiny negative `shadow.bias` (`-0.0001`).
- On `SpotLight`/`PointLight`, shadow frustum `fov`/`far` are derived from `angle`/`shadow.focus` and `distance`.
- For static sets, freeze shadows: `light.shadow.autoUpdate = false; light.shadow.needsUpdate = true;`. Re-trigger `needsUpdate = true` only when casters move.
- Contact grounding: Three.js core has no `ContactShadows` (that's drei); fake cheap crisp grounding with a radial-gradient multiply/alpha quad directly under feet/bases (offset `y = 0.002` to prevent z-fighting).

## 6. GLTF/GLB Loading, Rigs & Animation

- Configure `GLTFLoader` with decoders matching your assets: `DRACOLoader`, `MeshoptDecoder` (`EXT_meshopt_compression` / `KHR_meshopt_compression` fail without it), and `KTX2Loader().detectSupport(renderer)`.
- **Cloning rigged characters:** `model.clone()` shares the skeleton so copies mirror the original! Always use `SkeletonUtils.clone(model)`.
- **Mixer order:** `AnimationMixer.update(delta)` overwrites bone transforms—apply procedural head/look-at overrides **after** `mixer.update()`, never before.
- Share one `AnimationClip` across multiple mixers rather than duplicating clip data. For deterministic frame rendering at absolute time `t`, call `mixer.setTime(t)` (or seek action time + `mixer.update(0)`) and `updateMatrixWorld(true)`.
- Validate custom tracks (`clip.validate()`); `times.length * valueSize` must equal `values.length`. Rewind finished one-shots with `action.reset()`, not `clip.resetDuration()`.

## 7. Post-Processing (Keep Lean)

- On `WebGLRenderer`, build `EffectComposer` chains in linear order: `RenderPass` → linear effects (`UnrealBloomPass`, etc.) → `SMAAPass` → `OutputPass` last (applies tone mapping & sRGB once). `FXAAPass` goes *after* `OutputPass` only if used.
- Prefer **renderer built-in effects** (`outputBufferType: THREE.HalfFloatType` + `renderer.setEffects([bloomPass])`) when you only need a pass or two and want automatic MSAA and tone mapping.
- `SSAOPass`, `SAOPass`, `GTAOPass`, `SSRPass`, `TAARenderPass`, and `GammaCorrectionShader` are **removed in r188**. Bake AO into `aoMap` on WebGL (or use third-party `n8ao`), or use `WebGPURenderer` + `RenderPipeline` + TSL `ao()`.
- Keep bloom restrained (`threshold >= 0.85`, modest `strength`) so emissive accents glow without washing out midtones.

## 8. Performance & Disposal for Modest GPUs (~4 GB VRAM)

- **Texture VRAM math:** an uncompressed 2048×2048 RGBA8 map with mipmaps uses ~22 MB VRAM. Author color maps at **1024×1024** (~5.5 MB) or **KTX2** (stays block-compressed in VRAM).
- **Draw calls:** inspect `renderer.info.render.calls` and `renderer.info.memory` *after* `render()`. Merge static same-material meshes, use `InstancedMesh` for repeats, and `BatchedMesh` for mixed geometries sharing one material. Avoid `MeshPhysicalMaterial` with `transmission > 0` unless needed—it triggers a full second opaque scene pass.
- **Static transforms:** set `matrixAutoUpdate = false; updateMatrix();` on scenery that never moves.
- **Compile upfront:** call `await renderer.compileAsync(scene, camera)` during scene boot so frame 0 doesn't stall.
- **Avoid runtime shader recompiles:** never add/remove lights or toggle `castShadow`, `transparent`, `side`, or map slots per shot; toggle light `intensity` instead.
- **Full teardown:** `object.dispose()` does **not** recurse or free geometries/materials/textures, and `material.dispose()` leaves its textures alive. Traverse the subtree and dispose geometries, materials, and unshared textures explicitly.

## Common r188 Pitfalls (Quick Diff)

| Avoid (legacy) | Use (r188) |
|---|---|
| `RGBELoader` | `HDRLoader` (`three/addons/loaders/HDRLoader.js`) |
| `new THREE.Clock()` | `new THREE.Timer()` (call `timer.update()` first each frame) |
| `THREE.PCFSoftShadowMap` | `THREE.PCFShadowMap` |
| `three/examples/jsm/...` | `three/addons/...` |
| `requestAnimationFrame(loop)` | `renderer.setAnimationLoop(loop)` (or explicit `renderAt(t)` in capture) |
| `GammaCorrectionShader` | `OutputPass` |
| `new THREE.PostProcessing(r)` | `new THREE.RenderPipeline(r)` (WebGPU) |
| `model.clone()` on skinned mesh | `SkeletonUtils.clone(model)` |
| `USDZLoader` | `USDLoader` |
| `envMapIntensity` for `scene.environment` | `scene.environmentIntensity` |
| `render.calls` on WebGPU | `render.drawCalls` per frame |

## WebGPU & TSL Note

If targeting `WebGPURenderer` (`three/webgpu` + `three/tsl`): map all four import keys (`three`, `three/webgpu`, `three/tsl`, `three/addons/`), `await renderer.init()` before touching the renderer, set an explicit opaque `scene.background` (WebGPU canvas defaults transparent), and use `RenderPipeline` with `pass()` + `three/addons/tsl/display/*.js`. Use `CubeRenderTarget` instead of `WebGLCubeRenderTarget` and `renderer.getMaxAnisotropy()` instead of `renderer.capabilities`.
