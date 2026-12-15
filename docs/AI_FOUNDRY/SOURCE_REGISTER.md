# AI Foundry — source register

**Checked:** 2026-12-16. Links are upstream discovery points, not proof of compatibility, maintenance quality, redistribution rights or tested integration. Pin exact release/commit and review the license before bundling.

| Component | Official source | Intended role | Acquisition note |
|---|---|---|---|
| Ollama | https://github.com/ollama/ollama | Local LLM runtime | Download platform release; preserve installer checksum and license notices |
| llama.cpp | https://github.com/ggml-org/llama.cpp | CPU/GPU quantized inference | Build per target or acquire verified release binary |
| ComfyUI | https://github.com/Comfy-Org/ComfyUI | Node-based image/video generation | Pin core and every custom node separately |
| Diffusers | https://github.com/huggingface/diffusers | Diffusion pipelines | Python wheelhouse and model files are separate |
| PyTorch | https://github.com/pytorch/pytorch | Tensor runtime | Platform/CUDA/ROCm-specific wheels |
| whisper.cpp | https://github.com/ggml-org/whisper.cpp | Offline ASR | Source and GGML model files acquired separately |
| vLLM | https://github.com/vllm-project/vllm | High-throughput serving | Linux/GPU-focused; not a default desktop dependency |
| ONNX Runtime | https://github.com/microsoft/onnxruntime | Portable inference | Provider-specific binaries and drivers |
| Blender | https://www.blender.org/ | 3D, animation, VFX, rendering | Existing Media Foundry authority |
| Kdenlive | https://kdenlive.org/ | Non-linear video editing | Existing Media Foundry authority |
| FFmpeg | https://ffmpeg.org/ | Media probe/transcode/render | Build configuration and codec license review |
| Krita | https://krita.org/ | Painting and frame animation | Existing Media Foundry authority |
| FreeCAD | https://www.freecad.org/ | Parametric CAD | Existing engineering toolchain |
| KiCad | https://www.kicad.org/ | Schematic and PCB design | Existing engineering toolchain |
| OpenVINO | https://github.com/openvinotoolkit/openvino | Optimized inference | Device/plugin support must be verified |
| Apache TVM | https://github.com/apache/tvm | Model compilation | Compiler/toolchain and target-specific validation |
| TensorFlow Lite / LiteRT | https://ai.google.dev/edge/litert | Edge inference | Delegate and accelerator support varies |
| ESP-IDF | https://github.com/espressif/esp-idf | ESP32 firmware | Board/SoC and toolchain version must be pinned |
| Zephyr | https://github.com/zephyrproject-rtos/zephyr | Embedded RTOS | Board support and west manifest revisions |
| ROS 2 | https://github.com/ros2/ros2 | Robotics middleware | Distribution, OS and dependency matrix required |

## Model repositories

- Qwen: https://huggingface.co/Qwen
- Gemma: https://huggingface.co/google
- DeepSeek: https://huggingface.co/deepseek-ai
- Mistral: https://huggingface.co/mistralai
- Whisper: https://huggingface.co/openai
- Stability AI: https://huggingface.co/stabilityai
- Black Forest Labs: https://huggingface.co/black-forest-labs
- Wan: https://huggingface.co/Wan-AI
- Lightricks: https://huggingface.co/Lightricks
- Tencent Hunyuan: https://huggingface.co/tencent
- Meta AudioCraft: https://github.com/facebookresearch/audiocraft

## Evidence policy

For every acquired artifact record: canonical upstream URL, owner, repository/model ID, immutable revision, retrieval timestamp, file list, byte size, SHA-256, license identifier and URL, model card/notice snapshot, platform, tool version, acquisition command, review status and local bundle path. Re-check upstream before each release; never assume a moving branch or model tag is immutable.
