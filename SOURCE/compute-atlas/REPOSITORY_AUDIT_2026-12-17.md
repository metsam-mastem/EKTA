# ممیزی فنی ۱۱۱ مخزن و PDF «دانلود»

تاریخ ممیزی: 2026-12-17
دامنه: فهرست ۱۱۱ مخزن یکتای EKTA، قابلیت‌های فعلی EKTA و PDF اصلی Dropbox با عنوان «دانلود .pdf».
وضعیت: ممیزی قابلیت‌محور و مقایسه‌ای انجام شد؛ ممیزی عمیق کد، build، امنیت و مجوز تک‌تک upstreamها هنوز NOT RUN است.

## 1. نتیجه اجرایی
- ورودی: 111 مخزن یکتا.
- KEEP: 51 مخزن برای فهرست دریافت اولیه.
- CONDITIONAL: 43 مخزن فقط با workload و معیار پذیرش مشخص.
- DROP: 17 مخزن حذف از دریافت اولیه به‌علت هم‌پوشانی، هزینه یا اولویت پایین.
- HOLD: 0 مخزن نیازمند بررسی تکمیلی.
- KEEP به معنی تأیید مجوز یا امنیت نیست؛ هر منبع پیش از دریافت باید commit، license، dependency و اندازه preflight شود.

## 2. ممیزی تک‌تک ۱۱۱ مخزن
| # | شناسه | upstream | نقش و تصمیم |
|---:|---|---|---|
| 1 | opencolorio | AcademySoftwareFoundation/OpenColorIO | رنگ‌مدیریت و تبدیل فضای رنگ برای DCC/VFX | **KEEP** — مکمل OpenEXR و OpenImageIO |
| 2 | openexr | AcademySoftwareFoundation/openexr | فرمت HDR چندلایه برای رندر و VFX | **KEEP** — قالب تبادل اصلی |
| 3 | openimageio | AcademySoftwareFoundation/OpenImageIO | خواندن و نوشتن فرمت‌های تصویر و texture | **KEEP** — مکمل Blender و OpenEXR |
| 4 | opentimelineio | AcademySoftwareFoundation/OpenTimelineIO | مدل و تبادل timeline بین ابزارهای تدوین | **KEEP** — لایه interoperability مستقل |
| 5 | aider | Aider-AI/aider | عامل کدنویسی ترمینالی متصل به Git و مدل محلی | **KEEP** — سبک و مناسب شروع |
| 6 | alicevision | alicevision/AliceVision | کتابخانه photogrammetry و بازسازی سه‌بعدی | **CONDITIONAL** — Meshroom بر همین هسته ساخته شده |
| 7 | meshroom | alicevision/Meshroom | رابط و workflow گرافیکی photogrammetry | **CONDITIONAL** — فقط در صورت نیاز UI؛ هسته با AliceVision مشترک است |
| 8 | openhands | All-Hands-AI/OpenHands | محیط عامل توسعه با اجرای ابزار و مرورگر | **CONDITIONAL** — سنگین و نیازمند sandbox؛ با Aider هم‌پوشانی |
| 9 | arrow | apache/arrow | قالب ستونی و ابزار تبادل داده | **CONDITIONAL** — در MVP با DuckDB و Polars شروع شود |
| 10 | ardour | Ardour/ardour | DAW ضبط، ویرایش و میکس چندترکه | **KEEP** — نرم‌افزار کامل تولید صوت |
| 11 | audacity | audacity/audacity | ویرایشگر صوت waveform | **CONDITIONAL** — با Ardour بخشی از قابلیت‌ها هم‌پوشان است |
| 12 | stable-diffusion-webui | AUTOMATIC1111/stable-diffusion-webui | رابط وب تولید تصویر Stable Diffusion | **DROP** — ComfyUI workflow graph منعطف‌تری دارد |
| 13 | litellm | BerriAI/litellm | درگاه و proxy یکپارچهٔ مدل‌ها | **CONDITIONAL** — برای چند provider مفید؛ در حالت کاملاً آفلاین اولویت پایین |
| 14 | blender | blender/blender | موتور DCC مدل‌سازی، انیمیشن و رندر | **KEEP** — موتور پایهٔ سه‌بعدی |
| 15 | buildroot | buildroot/buildroot | ساخت Linux کوچک برای embedded | **CONDITIONAL** — در کنار Yocto فقط با نیاز متفاوت |
| 16 | bullet3 | bulletphysics/bullet3 | کتابخانه فیزیک rigid-body و collision | **CONDITIONAL** — گزینه جایگزین MuJoCo؛ فقط برای workload مشخص |
| 17 | cadquery | CadQuery/cadquery | CAD پارامتریک script-first با Python | **KEEP** — مکمل FreeCAD |
| 18 | comfyui | Comfy-Org/ComfyUI | موتور node-graph برای workflowهای generative | **KEEP** — انتخاب اصلی workflow تولید رسانه |
| 19 | crewai | crewAIInc/crewAI | فریم‌ورک چندعاملی role/task based | **DROP** — هم‌پوشان با LangGraph و PydanticAI |
| 20 | haystack | deepset-ai/haystack | چارچوب RAG و pipeline جست‌وجو | **CONDITIONAL** — جایگزین RAG اختصاصی؛ هم‌زمان با LlamaIndex لازم نیست |
| 21 | duckdb | duckdb/duckdb | دیتابیس تحلیلی embedded و SQL روی فایل | **KEEP** — مناسب local-first analytics |
| 22 | box2d | erincatto/box2d | موتور فیزیک دوبعدی | **DROP** — در MVP از physics خود Godot استفاده شود |
| 23 | carla | falkTX/Carla | میزبان و مدیریت audio plugin و routing | **CONDITIONAL** — این Carla شبیه‌ساز خودرویی نیست |
| 24 | fenicsx | FEniCS/dolfinx | حل PDE و روش اجزای محدود | **CONDITIONAL** — solver علمی تخصصی و نیازمند build مستقل |
| 25 | ffmpeg | FFmpeg/FFmpeg | موتور codec، demux/mux و filter رسانه | **KEEP** — پایهٔ رسانه؛ build flags و GPL/LGPL مهم‌اند |
| 26 | freecad | FreeCAD/FreeCAD | CAD پارامتریک و مدل‌سازی مهندسی | **KEEP** — موتور پایه CAD |
| 27 | freerouting | freerouting/freerouting | autorouter برد PCB | **CONDITIONAL** — مکمل KiCad؛ کیفیت باید روی corpus سنجیده شود |
| 28 | llama.cpp | ggml-org/llama.cpp | اجرای محلی مدل GGUF روی CPU/GPU و ARM | **KEEP** — پایه inference آفلاین |
| 29 | whisper.cpp | ggml-org/whisper.cpp | پیاده‌سازی C/C++ برای ASR محلی | **KEEP** — قابل‌حمل و مناسب ARM64 |
| 30 | gimp | GNOME/gimp | ویرایشگر raster عمومی | **CONDITIONAL** — با Krita و ابزارهای تصویر هم‌پوشانی دارد |
| 31 | godot | godotengine/godot | موتور بازی دوبعدی/سه‌بعدی | **KEEP** — موتور پایه game/application |
| 32 | mujoco | google-deepmind/mujoco | شبیه‌ساز فیزیک و رباتیک | **KEEP** — baseline شبیه‌سازی رباتیک |
| 33 | faust | grame-cncm/faust | زبان و compiler برای DSP real-time | **KEEP** — مکمل Ardour |
| 34 | gstreamer | GStreamer/gstreamer | چارچوب pipeline رسانه و streaming | **KEEP** — مکمل FFmpeg با نقش متفاوت |
| 35 | kokoro | hexgrad/kokoro | مدل TTS | **CONDITIONAL** — با Piper هم‌پوشانی؛ کیفیت زبان باید آزمون شود |
| 36 | horizon-eda | horizon-eda/horizon | محیط EDA جایگزین برای PCB | **DROP** — با KiCad و LibrePCB هم‌پوشان |
| 37 | open-sora | hpcaitech/Open-Sora | پروژه پژوهشی تولید ویدئو با مدل بزرگ | **DROP** — هزینه مدل و سخت‌افزار بالا؛ جایگزین‌های دیگر |
| 38 | diffusers | huggingface/diffusers | کتابخانه pipelineهای diffusion | **KEEP** — runtime library مستقل از UI |
| 39 | huggingface-hub | huggingface/huggingface_hub | کلاینت دریافت و مدیریت مدل/dataset | **KEEP** — revision pin و cache |
| 40 | transformers | huggingface/transformers | کتابخانه مدل‌های زبانی و tokenizerها | **KEEP** — پایه مدل‌لودینگ |
| 41 | imagemagick | ImageMagick/ImageMagick | ابزار CLI تبدیل و پردازش تصویر | **CONDITIONAL** — با OpenImageIO و libvips هم‌پوشان |
| 42 | invokeai | invoke-ai/InvokeAI | رابط تولید تصویر diffusion | **DROP** — ComfyUI انتخاب workflow اصلی است |
| 43 | open3d | isl-org/Open3D | پردازش point cloud و هندسه | **CONDITIONAL** — برای LiDAR و point cloud مفید |
| 44 | dvc | iterative/dvc | نسخه‌بندی dataset و model artifact | **CONDITIONAL** — با provenance و registry EKTA هم‌پوشانی |
| 45 | jax | jax-ml/jax | محاسبات عددی/ML با XLA و autodiff | **CONDITIONAL** — فقط برای workload مشخص در کنار PyTorch |
| 46 | kdenlive | KDE/kdenlive | NLE تدوین ویدئو مبتنی بر MLT | **KEEP** — یک UI تدوین انتخابی |
| 47 | krita | KDE/krita | نقاشی دیجیتال و illustration raster | **CONDITIONAL** — نقش تخصصی؛ با GIMP بخشی هم‌پوشانی دارد |
| 48 | kicad-source-mirror | KiCad/kicad-source-mirror | سورس EDA شماتیک و PCB | **KEEP** — انتخاب پایه EDA |
| 49 | paraview | Kitware/ParaView | تحلیل و visualization داده‌های علمی و mesh | **KEEP** — مکمل solverها |
| 50 | langchain | langchain-ai/langchain | چارچوب عمومی اپلیکیشن LLM | **DROP** — با LangGraph و PydanticAI هم‌پوشانی |
| 51 | langgraph | langchain-ai/langgraph | ارکستراسیون stateful و graph-based برای agent | **KEEP** — انتخاب orchestration |
| 52 | librepcb | LibrePCB/LibrePCB | محیط EDA جایگزین | **DROP** — جایگزین KiCad؛ نگه‌داری هم‌زمان لازم نیست |
| 53 | librosa | librosa/librosa | تحلیل و feature extraction صوتی Python | **CONDITIONAL** — برای پژوهش صوتی |
| 54 | libvips | libvips/libvips | پردازش تصویر کم‌حافظه و پرسرعت | **CONDITIONAL** — با OpenImageIO/ImageMagick هم‌پوشانی |
| 55 | ltx-video | Lightricks/LTX-Video | پروژه/مدل تولید ویدئو AI | **CONDITIONAL** — مدل‌محور؛ نیازمند benchmark و license review |
| 56 | gmsh | live-clones/gmsh | مولد هندسه و mesh برای FEM/CFD | **KEEP** — مفید؛ مخزن فعلی mirror است و باید upstream رسمی pin شود |
| 57 | luxcorerender | LuxCoreRender/LuxCore | موتور رندر فیزیکی مستقل | **CONDITIONAL** — Blender دارای Cycles/Eevee است |
| 58 | autogen | microsoft/autogen | فریم‌ورک agentهای چندگانه Microsoft | **DROP** — با LangGraph/PydanticAI هم‌پوشانی |
| 59 | onnxruntime | microsoft/onnxruntime | runtime اجرای مدل ONNX | **KEEP** — مکمل llama.cpp و PyTorch |
| 60 | semantic-kernel | microsoft/semantic-kernel | SDK orchestration و اتصال LLM به ابزار | **DROP** — با LangGraph/PydanticAI هم‌پوشانی |
| 61 | milvus | milvus-io/milvus | پایگاه داده برداری توزیع‌شده | **DROP** — Qdrant برای local-first ساده‌تر است |
| 62 | mlt | mltframework/mlt | چارچوب multimedia/timeline و backend تدوین | **KEEP** — زیرساخت Kdenlive |
| 63 | shotcut | mltframework/shotcut | NLE دسکتاپ مبتنی بر MLT | **DROP** — با Kdenlive و MLT هم‌پوشان |
| 64 | pbrt-v4 | mmp/pbrt-v4 | renderer پژوهشی physically based | **CONDITIONAL** — برای تحقیق رندر؛ نه موتور روزمره |
| 65 | mcp-python-sdk | modelcontextprotocol/python-sdk | SDK رسمی Python برای MCP server/client | **KEEP** — پایه adapterهای MCP |
| 66 | mcp-servers | modelcontextprotocol/servers | مجموعه reference MCP servers | **CONDITIONAL** — فقط serverهای منتخب؛ Git server با EKTA تکراری |
| 67 | n8n | n8n-io/n8n | اتوماسیون workflow self-hosted | **CONDITIONAL** — برای اتصال سامانه‌ها؛ نه جایگزین runtime EKTA |
| 68 | natron | NatronGitHub/Natron | Node-based compositing و VFX | **CONDITIONAL** — مکمل تخصصی Blender compositor |
| 69 | ngspice | ngspice/ngspice | شبیه‌ساز SPICE مدار آنالوگ/مختلط | **KEEP** — پایه شبیه‌سازی الکترونیک |
| 70 | numpy | numpy/numpy | آرایه و محاسبات عددی Python | **KEEP** — dependency پایه علمی |
| 71 | instant-ngp | NVlabs/instant-ngp | Neural graphics primitives و neural rendering | **DROP** — پژوهشی و GPU-heavy |
| 72 | olive | olive-editor/olive | ویرایشگر ویدئو غیرخطی | **DROP** — بلوغ/پایداری و overlap با Kdenlive |
| 73 | ollama | ollama/ollama | مدیریت و ارائه مدل محلی با API | **CONDITIONAL** — wrapper راحت؛ در صورت runtime مستقیم EKTA ضروری نیست |
| 74 | opencascade | Open-Cascade-SAS/OCCT | هسته هندسه BREP/CAD | **KEEP** — kernel اصلی FreeCAD و CAD |
| 75 | whisper | openai/whisper | مدل و پیاده‌سازی Python مرجع ASR | **DROP** — برای ARM64 اولویت با whisper.cpp |
| 76 | opencv | opencv/opencv | کتابخانه بینایی ماشین و پردازش تصویر | **KEEP** — پایه computer vision |
| 77 | openfoam | OpenFOAM/OpenFOAM-dev | چارچوب CFD و مکانیک سیالات محاسباتی | **KEEP** — solver تخصصی مستقل |
| 78 | openmdao | OpenMDAO/OpenMDAO | چارچوب multidisciplinary design optimization | **CONDITIONAL** — فقط برای workload بهینه‌سازی سیستم |
| 79 | openscad | openscad/openscad | CAD مبتنی بر زبان توصیفی | **CONDITIONAL** — مکمل CadQuery با DSL متفاوت |
| 80 | opentoonz | opentoonz/opentoonz | ابزار 2D animation | **CONDITIONAL** — حوزه تخصصی خارج از Blender |
| 81 | oras | oras-project/oras | ابزار OCI artifact registry/client | **CONDITIONAL** — برای artifact cache مفید؛ در فاز اول لازم نیست |
| 82 | paddleocr | PaddlePaddle/PaddleOCR | OCR و document understanding چندزبانه | **CONDITIONAL** — مدل/dependency سنگین؛ با Tesseract مقایسه شود |
| 83 | petsc | petsc/petsc | کتابخانه solverهای موازی عددی/HPC | **CONDITIONAL** — برای workloadهای علمی بزرگ |
| 84 | openusd | PixarAnimationStudios/OpenUSD | استاندارد و ابزار scene interchange سه‌بعدی | **KEEP** — زیرساخت تبادل asset و scene |
| 85 | polars | pola-rs/polars | DataFrame engine سریع و lazy | **KEEP** — مکمل DuckDB برای ETL |
| 86 | chrono | projectchrono/chrono | شبیه‌سازی multibody و vehicle dynamics | **CONDITIONAL** — مکمل MuJoCo برای مهندسی خودرو/مکانیک |
| 87 | pydantic-ai | pydantic/pydantic-ai | چارچوب type-safe برای agentها و ابزار مدل | **KEEP** — برای agent محدود و قابل اعتبارسنجی |
| 88 | executorch | pytorch/executorch | runtime استقرار PyTorch روی edge/mobile | **KEEP** — برای deployment موبایل/ARM |
| 89 | pytorch | pytorch/pytorch | چارچوب tensor، آموزش و اجرای مدل | **KEEP** — هسته AI development |
| 90 | qdrant | qdrant/qdrant | پایگاه داده برداری قابل اجرای محلی | **KEEP** — انتخاب vector store؛ فقط پس از اثبات نیاز |
| 91 | embree | RenderKit/embree | کتابخانه شتاب‌دهی ray tracing | **CONDITIONAL** — ممکن است در build Blender موجود باشد |
| 92 | piper | rhasspy/piper | موتور TTS محلی و سبک | **KEEP** — انتخاب پایه TTS؛ زبان/voice جداگانه تست شود |
| 93 | llama-index | run-llama/llama_index | چارچوب data/RAG ingestion و retrieval | **DROP** — با Haystack و RAG اختصاصی EKTA هم‌پوشان |
| 94 | scipy | scipy/scipy | الگوریتم‌های علمی، optimization و sparse compute | **KEEP** — پایه scientific stack |
| 95 | sofa | sofa-framework/sofa | چارچوب simulation تعاملی و multiphysics | **CONDITIONAL** — تخصصی؛ فقط با use case مشخص |
| 96 | solvespace | solvespace/solvespace | CAD پارامتریک سبک و constraint-based | **DROP** — FreeCAD/CadQuery پوشش گسترده‌تری دارند |
| 97 | supercollider | supercollider/supercollider | زبان و محیط synthesis و audio server | **CONDITIONAL** — مکمل خلاقانه audio DSP |
| 98 | sympy | sympy/sympy | محاسبات نمادین و جبر در Python | **KEEP** — مکمل NumPy/SciPy |
| 99 | synfig | synfig/synfig | ابزار 2D vector animation | **CONDITIONAL** — با OpenToonz هم‌پوشانی جزئی |
| 100 | faster-whisper | SYSTRAN/faster-whisper | پیاده‌سازی ASR مبتنی بر CTranslate2 | **CONDITIONAL** — برای سرور مناسب؛ ARM64 اولویت whisper.cpp |
| 101 | tesseract | tesseract-ocr/tesseract | OCR متن‌باز مبتنی بر LSTM | **KEEP** — پایه OCR؛ traineddata جداگانه |
| 102 | openroad | The-OpenROAD-Project/OpenROAD | موتور طراحی فیزیکی RTL-to-GDS | **KEEP** — هسته open-source ASIC flow |
| 103 | openroad-flow | The-OpenROAD-Project/OpenROAD-flow-scripts | اسکریپت‌ها و flowهای مرجع OpenROAD | **KEEP** — workflow لازم برای استفاده از موتور |
| 104 | sentence-transformers | UKPLab/sentence-transformers | ساخت embedding و semantic similarity | **KEEP** — مکمل Qdrant؛ وزن مدل جداست |
| 105 | tripo-sr | VAST-AI-Research/TripoSR | مدل پژوهشی تبدیل تصویر به 3D | **CONDITIONAL** — وزن/مجوز/سخت‌افزار باید بررسی شود |
| 106 | verilator | verilator/verilator | شبیه‌ساز و lint سطح بالا برای RTL | **KEEP** — پایه verification سخت‌افزار دیجیتال |
| 107 | vllm | vllm-project/vllm | سرور inference با throughput بالا برای GPU | **CONDITIONAL** — برای GPU server؛ برای گوشی مناسب نیست |
| 108 | wan | Wan-Video/Wan2.1 | اکوسیستم مدل تولید ویدئوی Wan | **CONDITIONAL** — وزن حجیم و مجوز/VRAM جداگانه |
| 109 | yocto-poky | yoctoproject/poky | سیستم ساخت توزیع Linux سفارشی embedded | **KEEP** — برای پلتفرم‌های محصولی؛ Buildroot گزینه سبک‌تر |
| 110 | nextpnr | YosysHQ/nextpnr | Place-and-route برای FPGAهای پشتیبانی‌شده | **KEEP** — مکمل Yosys برای FPGA flow |
| 111 | yosys | YosysHQ/yosys | سنتز RTL و logic synthesis | **KEEP** — هسته open-source FPGA/ASIC flow |

## 3. حذف تکرار و انتخاب موتور
- تولید تصویر: ComfyUI انتخاب شد؛ AUTOMATIC1111 و InvokeAI از دریافت اولیه حذف شدند.
- Agent orchestration: LangGraph و PydanticAI انتخاب شدند؛ CrewAI، AutoGen، LangChain و Semantic Kernel حذف شدند.
- RAG: ingestion/provenance موجود EKTA به‌همراه Qdrant و sentence-transformers؛ Haystack/LlamaIndex/Milvus فقط جایگزین‌های مشروط.
- ASR: whisper.cpp انتخاب شد؛ Whisper Python حذف و faster-whisper مشروط شد.
- TTS: مخزن قدیمی rhasspy/piper آرشیو شده است؛ OHF-Voice/piper1-gpl به‌عنوان upstream فعال جایگزین شد. مجوز کد GPL-3.0 است و voice models مجوز مستقل دارند؛ Kokoro همچنان جایگزین مشروط است.
- EDA: KiCad انتخاب شد؛ HorizonEDA و LibrePCB حذف شدند؛ FreeRouting مکمل مشروط است.
- تدوین: FFmpeg + OpenTimelineIO + MLT/Kdenlive؛ Shotcut و Olive حذف شدند.
- CAD: FreeCAD + Open CASCADE + CadQuery؛ SolveSpace حذف و OpenSCAD مشروط شد.
- فیزیک: MuJoCo baseline؛ Bullet/Box2D و Chrono/SOFA فقط با نیاز تخصصی.
- Runtime AI: llama.cpp + ONNX Runtime + PyTorch + ExecuTorch؛ Ollama/vLLM مشروط به نوع میزبان.

## 4. قابلیت‌های موجود EKTA که نباید دوباره پیاده‌سازی شوند
- Git از قبل زیرساخت خود مخزن است؛ docs/SOURCE_TOOLS.md تحلیل branch/HEAD/working-tree/commit activity محلی را دارد. Gitea و MCP Git server در فهرست پایه نیستند. Git CLI قابل‌حمل برای هر OS هدف، مسئله deployment جداست.
- Source Registry و schema موجودند: SOURCE/registry/catalog.json و SOURCE/schemas/source-record.schema.json.
- ZIP inspection، SHA-256، کشف license file، بررسی مسیر ناامن و dataset deduplication در docs/SOURCE_TOOLS.md وجود دارد.
- قرارداد Adapter و Toolbox در docs/EKTA_STUDIO/TOOL_ADAPTERS.md و docs/UNIVERSAL_WORKBENCH/TOOLBOX_AND_ADAPTER_CONTRACT.md تعریف شده‌اند.
- Processing Adapter Runtime فعلی فقط normalization و provenance hash محدود دارد؛ worker scheduler، sandbox، vector DB، hardware I/O و اجرای subprocess هنوز فعال نیستند. پس موتورهای upstream لازم‌اند اما باید با adapterهای کنترل‌شده متصل شوند.

## 5. PDF: دامنه کامل قابلیت‌ها
فایل اصلی Dropbox با عنوان «دانلود .pdf» واکشی شد؛ متن استخراج‌شده حدود 103,655 نویسه و 2,160 خط دارد. نسخه‌های طرح شامل Offline Empire، Sovereign Titan Bunker v2/v3 و Omniscience Bunker v4 هستند.

### 5.1 مجموعه‌های فنی موجود در PDF
1. Toolchains: C/C++، GCC/Clang/LLVM، NASM/GAS، GDB، Rust/rustup/Cargo، Go، Node.js/NPM، PHP، Java، Android SDK/NDK، Visual Studio، CMake/Ninja.
2. Package vaults: Python wheels (FastAPI/Django/Flask، HTTP clients، Scrapy، NumPy/Pandas/SciPy/scikit-learn، SQLAlchemy/Pydantic/Pytest)، Cargo (Tokio/Axum/Tonic/SQLx/embedded-hal/probe-rs/Candle)، NPM (React/Next/Express/Prisma/Zod/MCP SDK)، vcpkg (Boost/OpenCV/Eigen/gRPC/Protobuf/SQLite).
3. EDA/FPGA/embedded: KiCad، Ngspice، LTspice، Icarus Verilog، Verilator، Yosys، GTKWave، PlatformIO، arm-none-eabi-gcc، avr-gcc، ESP-IDF، OpenOCD، probe-rs، esptool، avrdude، flashrom، sigrok/PulseView.
4. Mobile/device service: ADB/Fastboot، scrcpy، Qualcomm QPST/QFIL و bkerler/edl، MediaTek SP Flash Tool و mtkclient، Samsung Odin/Heimdall، libimobiledevice/idevicerestore، OpenBoardView و programmer workflows.
5. AI: llama.cpp، Ollama، vLLM، PyTorch، Transformers، Diffusers، ComfyUI، Whisper/whisper.cpp، Piper/Kokoro؛ مدل‌های Qwen2.5 Coder، Llama 3.2، DeepSeek R1 Distill، FLUX، Wan 2.1 و HunyuanVideo.
6. Agents/MCP: Aider، OpenHands، LangGraph، CrewAI، AutoGen، n8n، MCP Python/TypeScript SDK و filesystem/git/database/serial/hardware servers.
7. Knowledge/RAG: ChromaDB یا Qdrant، embedding models، PDF/datasheet ingestion، Zeal/DevDocs، Kiwix و ZIMهای Wikipedia/StackOverflow.
8. Reverse engineering/security: Ghidra، Radare2/Cutter، Frida/Objection، Unicorn، angr، Binwalk، SecLists و firmware analysis.
9. Automation: Home Assistant، ESPHome، Mosquitto، Node-RED، OpenPLC، pymodbus و can-utils.
10. Reference data: datasheetهای STM32/ESP32/AVR، ARM/RISC-V/Intel manuals، I2C/SPI/USB/CAN specifications و PartKeepr.
11. Operations: Zstandard، tar/split، Ghostscript، archive manifests، health checker، dashboard، RAG indexer، hardware MCP server و installerهای Linux/Windows/Termux.

### 5.2 اشکالات فنی کشف‌شده در PDF
- دستورات git clone https://github.com فاقد owner/repository هستند و قابل اجرا نیستند.
- چند دستور mkdir brace expansion را در خط بعد از دستور آورده‌اند؛ به‌صورت مستقل اجرا می‌شود و پوشه‌ها را نمی‌سازد.
- pip download بدون تفکیک OS/architecture/Python ABI، wheel قابل‌استفاده برای Android/Termux، Linux x86_64 و Windows تولید نمی‌کند.
- npm install --prefer-offline در اولین اجرا تضمین offline بودن نمی‌دهد؛ lockfile، registry cache و integrity لازم است.
- cargo fetch به‌تنهایی binary/toolchain یا مستندات کامل را تضمین نمی‌کند؛ Cargo.lock، registry/index و target-specific dependencies باید تثبیت شوند.
- rustup doc --path مسیر مستندات را چاپ می‌کند، نه اینکه مستندات را به آرشیو مستقل کپی کند.
- winget و Visual Studio layout در مرحله دریافت به اینترنت و مجوز/حساب/اجزای انتخابی وابسته‌اند.
- tar|zstd|split بدون checksum قطعات، manifest، کنترل فضای staging و آزمون round-trip کافی نیست.
- repack کردن wheel/ZIP یا استخراج و حذف خودکار آرشیو می‌تواند metadata و اصالت فایل را تغییر دهد؛ original باید immutable بماند.
- hyper_compressor_v2.py پاک‌سازی و حذف فایل بر اساس نام/پسوند انجام می‌دهد؛ روی آرشیو مرجع اجرا نشود.
- omni_harvester.py از URLهای placeholder مانند github.com و githubusercontent.com استفاده می‌کند؛ crawler هنوز فهرست URL معتبر و provenance/license کامل ندارد.
- نمونه Hardware MCP دسترسی ADB و serial را به مدل می‌دهد؛ باید read-only default، allowlist، محدودیت command، تأیید برای write/flash و audit log داشته باشد.
- مدل‌های 7B/32B، FLUX و video generation برای گوشی 11 GiB RAM هدف یکسانی ندارند؛ مدل و runtime باید بر اساس device profile انتخاب شوند.
- PDF دو برآورد متناقض دارد: حدود 265–380GB در v2 و 350–490GB در v4. هم‌پوشانی cacheها و تفاوت دامنه‌ها باعث می‌شود این اعداد مبنای خرید/دانلود نباشند.

## 6. سیاست دریافت پیشنهادی برای PDF
| قلم | روش |
|---|---|
| سورس موتورهای KEEP | snapshot با commit ثابت و SHA-256 |
| package dependencies | dependency closure فقط از lockfile هر پروژه و به تفکیک target |
| toolchains | نسخه رسمی و معماری‌محور؛ جدا از source archives |
| model weights | مدل منتخب، revision و license pin؛ خارج از GitHub bulk download |
| datasheets/standards | URL رسمی، rights، revision و checksum |
| Kiwix/ZIM | انتخابی و جدا با بودجه ذخیره‌سازی مشخص |
| device repair tools | فقط پس از بررسی قانونی، chipset compatibility و threat model |
| Hardware MCP | adapter اختصاصی EKTA با read-only baseline و approval gate |
| archives | tar.zst چندبخشی با manifest و hash هر بخش و restore test |

## 7. حجم ذخیره‌سازی
عدد دقیق قبل از preflight همه releaseها، dependency closure و model revisions قابل اتکا نیست. سیاست جدید: source snapshots، package caches، toolchains، model weights، datasets و documents باید در manifestهای جدا با اندازه و hash ثبت شوند. فایل خام و بسته مشتق‌شده جدا بمانند؛ dedup بر اساس content hash انجام شود ولی original حذف نشود.

## 8. معماری آرشیو Dropbox
GitHub Actions → bounded acquisition workers → staging manifest → SHA-256/content-hash verification → Zstandard packaging → Dropbox durable archive → restore verification → EKTA source registry update.
- Actions برای metadata/preflight، دریافت محدود، تست و ساخت بسته استفاده شود؛ نه ذخیره دائمی.
- Dropbox برای آرشیو پایدار مناسب است؛ فایل‌های بزرگ با Upload Session و قطعه‌های حداکثر 150 MiB منتقل شوند و content_hash سمت Dropbox بررسی شود.
- هر بسته شامل manifest، upstream URL، commit/revision، license signals، target platform، byte size، SHA-256، Dropbox content_hash و restore test result باشد.
- GitHub Actions برای OAuth به Dropbox refresh token و app credentials در GitHub Secrets نیاز دارد. این اسرار از طریق ابزار متصل GitHub قابل ثبت نیستند؛ workflow آماده می‌شود اما فعال‌سازی امن به یک‌بار ثبت Secret توسط مالک حساب نیاز دارد.

## 9. وضعیت
| بررسی | نتیجه |
|---|---|
| واکشی متن PDF از Dropbox | PASS |
| استخراج ۱۱۱ مخزن از EKTA | PASS |
| بررسی وجود Git/Source Registry/Adapter contracts در EKTA | PASS |
| طبقه‌بندی قابلیت و هم‌پوشانی ۱۱۱ مخزن | PASS — قابلیت‌محور |
| ممیزی کد، مجوز و امنیت همه upstreamها | NOT RUN |
| preflight حجم فهرست منتخب | NOT RUN |
| دانلود سورس، package closure و model weights | NOT RUN |
| Dropbox upload و restore test | BLOCKED — OAuth secrets لازم است |
| build و benchmark چندمعماری | NOT RUN |

## 10. منابع داخلی
- فهرست اولیه: repository-set.json
- قرارداد Adapter: ../../docs/EKTA_STUDIO/TOOL_ADAPTERS.md
- قرارداد Toolbox: ../../docs/UNIVERSAL_WORKBENCH/TOOLBOX_AND_ADAPTER_CONTRACT.md
- Runtime: ../../docs/PROCESSING_ADAPTER_RUNTIME.md
- Source tools: ../../docs/SOURCE_TOOLS.md
- Gmsh mirror فعلی live-clones/gmsh بهتر است به gmsh-project/gmsh یا upstream رسمی GitLab pin شود.


## 11. یافته‌های خودکار preflight (51 ورودی قبلی)

- GitHub metadata preflight اجرا شد؛ 51 ورودی بررسی شدند: 47 مورد metadata/commit resolve شدند، 3 مورد به‌دلیل سقف 2 GiB/repository skip شدند و 1 مورد archived بود.
- GitHub-reported repository size مجموع 51 مورد حدود **30.19 GiB** است؛ این عدد اندازهٔ repository metadata است، نه اندازهٔ tarball snapshot و نه حجم نهایی نصب آفلاین.
- موارد بزرگ: FreeCAD حدود 2.94 GiB، Kdenlive حدود 5.23 GiB، KiCad حدود 4.39 GiB؛ Kdenlive از فهرست دریافت اولیه به CONDITIONAL منتقل شد. FreeCAD و KiCad به profile مستقل large منتقل شدند.
- Piper قدیمی rhasspy/piper آرشیو شده است؛ OHF-Voice/piper1-gpl جایگزین شد. این upstream حدود 25 MiB repository size و GPL-3.0 اعلام می‌کند؛ مدل‌های voice مجوز مستقل دارند.
- هیچ source archive یا model weight در این preflight دانلود نشد.


## 12. نتایج نهایی preflight فهرست پالایش‌شده

- 50 از 50 مخزن: `DRY_RUN_METADATA_RESOLVED`؛ همهٔ commit SHAها ثبت شدند؛ هیچ آرشیو سورس یا وزن مدل دانلود نشد.
- مجموع GitHub-reported repository size: **24.77 GiB**. این مقدار اندازهٔ metadata repository است و نباید به‌عنوان حجم tarball یا نصب آفلاین گزارش شود.
- توزیع اعلام مجوز از GitHub API: 17 `NOASSERTION`، 11 `Apache-2.0`، 9 `MIT`، 5 `BSD-3-Clause`، 3 `GPL-3.0`، 3 `LGPL-2.1` و 2 `ISC`.
- 17 مورد `NOASSERTION` پیش از استفاده تجاری نیازمند بررسی فایل LICENSE/NOTICE و وابستگی‌های bundled هستند؛ API metadata به‌تنهایی مجوز را اثبات نمی‌کند.
- manifest و commit pins در `preflight-manifest-2026-12-17.json` و `curated-repository-set.json` ثبت شده‌اند.


## 13. Model weight licensing: commercial gate

- FLUX.1-dev is explicitly non-commercial; it is excluded from commercial production. FLUX.1-schnell is the candidate alternative with Apache-2.0 signal.
- Wan2.1 T2V 1.3B declares Apache-2.0.
- HunyuanVideo uses Tencent Hunyuan Community License and the repository reports about 39.8 GB; it is not in the default download set.
- Model license is not inferred from inference-code license. Voice, tokenizer, training data and model weights require separate terms review.


## 14. Archive-content validation discovery: Ardour

The first bulk snapshot of `Ardour/ardour` was marked downloaded by the GitHub API transport, but inspection of the actual gzip archive showed it contained only `README-GITHUB.txt` (588 bytes), not the source tree. The repository marks its source as export-ignored for GitHub archive generation; a normal Git clone is required. This is a transport-valid but content-invalid archive and must not be used.

Correction implemented:
- `ardour` is tagged `GIT_WORKTREE` with required paths `libs/ardour`, `gtk2_ardour` and `wscript`.
- `source_fetcher.py` now supports pinned shallow Git worktree acquisition, recursive submodule initialization and source-tree archiving without .git metadata.
- Regular GitHub tarballs are checked as gzip tar archives; malformed/empty archives fail.
- A dedicated workflow `.github/workflows/source-acquisition-special.yml` was triggered automatically to acquire the correct Ardour source. Its final result must be read from its Actions run.
- The Ardour entry in bulk batch 5 is INVALID and is superseded by the special workflow artifact.


### 14.1 Special Ardour acquisition result

**PASS** The dedicated Git worktree workflow completed.

- Upstream commit: `2bc002fd6aa57359b237d73250e69802fdb7dd3c`
- Captured source tree: 6,782 tar members.
- Required source paths present: `libs/ardour`, `gtk2_ardour`, `wscript`.
- Git metadata excluded from source archive.
- Raw gzip archive: 23,506,063 bytes.
- Zstandard archive: 23,318,501 bytes.
- SHA-256: `cf1070211644ea49effd2a99b445bc14bfa597476a35b44e2d208621ba429845`
- GitHub Actions artifact: `ekta-ardour-source-50034882788`, 44.5 MiB including evidence.


## 15. Completed source acquisition

- **50/50** selected repositories have source snapshots: 49 standard GitHub snapshots plus the corrected Ardour Git worktree.
- Total downloaded upstream archive bytes, after replacing Ardour's invalid 588-byte placeholder: **3,369,550,719 bytes (3.138 GiB)**.
- The GitHub API repository-size sum remains **24.77 GiB**; it is metadata, not the actual source snapshot volume.
- Each batch produced a manifest and SHA-256. Cross-batch archive, commit and content validation is pending in the integrity-ledger workflow.
- No package dependency caches, SDKs, model weights or knowledge datasets are included in the 3.138 GiB figure.
