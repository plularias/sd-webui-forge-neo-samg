# sd-webui-forge-neo-samg

SAMG ([Spatial Adaptive Multi Guidance](https://arxiv.org/abs/2604.26503})) extension for SD WebUI Forge Neo. This extension is the unofficial implementation of spatial guidance optimization to improve generation quality. And it is specifically optimized for the anima model series (currently support anima p3).

## Installation

1. Clone this repository into your Forge `extensions/` directory.

```bash
cd extensions
git clone https://github.com/plularias/sd-webui-forge-neo-samg.git
```

2. Restart Forge Neo.
3. Locate the `SAMG (Spatial Adaptive Multi Guidance)` panel in the `txt2img` or `img2img` tabs.



## Parameter Guide

The extension provides three main controls to adjust the spatial adaptive guidance effect.

### Parameter Descriptions

- **ω_min**: Affects areas with high variance and complex details (e.g., facial features, hair junctions). Lower values result in weaker intervention, while excessively high values may cause edges to appear unnaturally hard.
- **ω_max**: Affects smoother areas and transitions (e.g., background gradients, lighting highlights). Lower values show less improvement in transitions, while high values may lead to over-sharpened contours.

### Recommended Settings

| **Parameter** | **Recommended (for Anima)** |
| ------------- | --------------------------- |
| **Enable**    | On                          |
| **ω_min**     | 1.5                         |
| **ω_max**     | 5.0                         |

## Examples

The following tests were conducted using `anima-preview3-base.safetensors` at 832x1216 resolution with a CFG scale of 4.5.

### Example A: Studio Portrait

**Prompt**: masterpiece, best quality, score_7, safe, year 2025, newest, highres, 1girl, solo, hatsune miku, vocaloid, aqua eyes, long turquoise twin tails, looking at viewer, gentle smile, upper body, sleeveless grey top, teal necktie, detached sleeves, pleated skirt, glossy hair, white studio backdrop, soft daylight, clean lineart, delicate shading, anime illustration.

#### ω_min Scan (Fixed ω_max=5.0)

| Setting | Preview |
| --- | --- |
| Base（SAMG off） | ![](assets/readme/studio-portrait/base.png) |
| `ω_min=0.5` | ![](assets/readme/studio-portrait/min-0.5.png) |
| `ω_min=1.0` | ![](assets/readme/studio-portrait/min-1.0.png) |
| `ω_min=1.5` | ![](assets/readme/studio-portrait/min-1.5.png) |
| `ω_min=2.0` | ![](assets/readme/studio-portrait/min-2.0.png) |

### ω_max Scan (Fixed ω\_min=1.5)

| Setting | Preview |
| --- | --- |
| Base（SAMG off） | ![](assets/readme/studio-portrait/base.png) |
| `ω_max=4.0` | ![](assets/readme/studio-portrait/max-4.0.png) |
| `ω_max=5.0` | ![](assets/readme/studio-portrait/max-5.0.png) |
| `ω_max=6.0` | ![](assets/readme/studio-portrait/max-6.0.png) |
| `ω_max=7.0` | ![](assets/readme/studio-portrait/max-7.0.png) |



### Example B: Night Performance

**Prompt**: masterpiece, best quality, score_7, safe, year 2025, newest, highres, 1girl, solo, hatsune miku, vocaloid, aqua eyes, long turquoise twin tails, full body, singing on a rooftop stage, microphone in hand, wind blown hair, dynamic pose, black pleated skirt, detached sleeves, thighhighs, neon city lights, night sky, rain glow, reflected light, cinematic backlight, strong rim light, anime illustration, detailed background.

#### ω_min Scan (Fixed ω_max=5.0)

| Setting | Preview |
| --- | --- |
| Base（SAMG off） | ![](assets/readme/rooftop-performance/base.png) |
| `ω_min=0.5` | ![](assets/readme/rooftop-performance/min-0.5.png) |
| `ω_min=1.0` | ![](assets/readme/rooftop-performance/min-1.0.png) |
| `ω_min=1.5` | ![](assets/readme/rooftop-performance/min-1.5.png) |
| `ω_min=2.0` | ![](assets/readme/rooftop-performance/min-2.0.png) |

### ω_max Scan (Fixed ω_min=1.5)

| Setting | Preview |
| --- | --- |
| Base（SAMG off） | ![](assets/readme/rooftop-performance/base.png) |
| `ω_max=4.0` | ![](assets/readme/rooftop-performance/max-4.0.png) |
| `ω_max=5.0` | ![](assets/readme/rooftop-performance/max-5.0.png) |
| `ω_max=6.0` | ![](assets/readme/rooftop-performance/max-6.0.png) |
| `ω_max=7.0` | ![](assets/readme/rooftop-performance/max-7.0.png) |


## Limitations

- This extension is currently validated primarily on the anima base model .
- It could be theoretically applied to SD 1.5, SDXL, Mugen, Flux.1, Flux Kontext, Flux.2-Klein, Chroma1-HD, Lumina-Image 2.0, Z-Image / Z-Image-Turbo, and ERNIE-Image, but these models have not been tested in this repository.
- Recommended values (ω_min=1.5, ω_max=5.0) serve as a stable starting point but may vary depending on specific prompts and seeds.

## Citation
```
@misc{li2026deltascoremattersspatial,
      title={Delta Score Matters! Spatial Adaptive Multi Guidance in Diffusion Models}, 
      author={Haosen Li and Wenshuo Chen and Lei Wang and Shaofeng Liang and Bowen Tian and Soning Lai and Yutao Yue},
      year={2026},
      eprint={2604.26503},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2604.26503}, 
}
```
