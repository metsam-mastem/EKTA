# ممیزی اکوسیستم اپلیکیشن‌های هوش مصنوعی موبایل — EKTA

**Audit ID:** EKTA-AISEA-MOBILE-APP-AUDIT-2026-12-19  
**تاریخ:** 2026-12-19 · **نسخه:** 0.1.0  
**وضعیت:** RESEARCHED / PROPOSED؛ نه IMPLEMENTED و نه VALIDATED  
**دامنه:** All Research  
**مبنا:** تصویر صفحه اصلی اندروید ارسالی کاربر

> این سند ممیزی منابع عمومی و طراحی است. ادعای مهندسی معکوس داخلی، دسترسی به کد خصوصی، تأیید نصب واقعی، آزمون امنیتی دستگاه یا تست عملی اپلیکیشن‌ها را مطرح نمی‌کند. ادعاهای سازنده با نتیجه آزمایش مستقل یکسان نیستند.

## 1. خلاصه اجرایی

در تصویر 12 نام متمایز دیده می‌شود: ChatGPT، Claude، Grok، DeepSeek، Devs.ai، WorkBuddy، Notebook، Vibe، Gemini، AndroidHarness، کلیپ‌کیبورد و Hermes Mobile. تعدادی از آیکون‌ها تکرار شده‌اند و نشان زرد روی برخی از آن‌ها دیده می‌شود؛ این می‌تواند ناشی از Dual Apps یا نسخه دوم باشد، اما بدون بررسی Android package name و installer قطعی نیست.

چهار دسته اصلی:
1. مدل و دستیار: ChatGPT، Claude، Grok، DeepSeek، Gemini.
2. Agent و اجرای وظیفه: Devs.ai، WorkBuddy، Vibe، Hermes Mobile.
3. محیط توسعه موبایل: AndroidHarness.
4. پژوهش و ورودی دانش: Notebook (احتمالاً NotebookLM) و کلیپ‌کیبورد (هویت نامشخص).

Dock پایین تصویر چهار آیکون دارد: یک آیکون چندرنگ نامشخص، Camera، Messages و Phone. نام برنامه اول از تصویر قابل استخراج نیست؛ سه مورد دیگر احتمالاً برنامه‌های سیستمی اندروید هستند و باید از App info تأیید شوند.

## 2. روش و سطوح شواهد

| کد | سطح | تعریف |
|---|---|---|
| S1 | تصویر | نام یا ظاهر قابل مشاهده در تصویر |
| S2 | منبع رسمی | وب‌سایت، مستندات یا صفحه فروشگاه سازنده |
| S3 | سورس عمومی | مخزن، کد، مجوز و تاریخچه عمومی |
| S4 | آزمایش دستگاه | بررسی نسخه نصب‌شده، package ID، مجوزها و رفتار واقعی |
| S5 | استنباط | نتیجه معماری یا پیشنهاد مهندسی که هنوز آزمایش نشده |

این ممیزی عمدتاً S1 تا S3 را پوشش می‌دهد. موارد S4 در این مرحله NOT RUN هستند.

## 3. شناسنامه برنامه‌ها

### 3.1 ChatGPT — OpenAI
**شناسایی:** نام و نشان در تصویر قابل مشاهده است (S1).  
**نقش محصول:** دستیار عمومی چندرسانه‌ای و محیط تعامل با قابلیت‌های ChatGPT.  
**نقش توسعه‌دهنده:** API و ابزارهای توسعه برای ساخت برنامه و اتصال ابزارها؛ مستندات توسعه ChatGPT به MCP Server و بسته‌بندی Skillها اشاره می‌کند.  
**قابلیت‌های قابل ارزیابی:** متن، تصویر، فایل، صوت، ابزارها، پژوهش و اتصال‌های کاری؛ دسترسی واقعی به قابلیت‌ها به پلن، منطقه، نسخه و rollout وابسته است.  
**مرز:** اپ مصرف‌کننده ChatGPT معادل API یا معماری داخلی OpenAI نیست.  
**پیشنهاد EKTA:** Provider Adapter مستقل، ثبت provenance پاسخ، سیاست مسیریابی مدل و ابزار؛ حافظه کانونیکال به تاریخچه یک فروشنده وابسته نشود.  
**منابع:** https://developers.openai.com/chatgpt ؛ https://help.openai.com/en/articles/6825453-chatgpt-release-notes

### 3.2 Claude — Anthropic
**نقش محصول:** دستیار مکالمه‌ای و کار با اسناد و توسعه.  
**قابلیت‌های رسمی API برای ارزیابی:** Messages API، Tool Use، اجرای کد، خروجی ساختاریافته، Computer Use، Web Search/Fetch، فایل و استناد به منابع.  
**مرز:** Computer Use و ابزارهای API قابلیت‌های پلتفرم توسعه هستند و نباید بدون آزمون به اپ موبایل نسبت داده شوند.  
**پیشنهاد EKTA:** Adapter برای پیام، ابزار و پاسخ ساختاریافته؛ مجوز ابزارها باید در Tool Gateway EKTA اعمال شود.  
**منبع:** https://claude.com/platform/api

### 3.3 Grok — xAI
**قابلیت‌های رسمی API مشاهده‌شده:** متن/کد و استدلال، Structured Outputs، Tool Calls، جست‌وجوی وب و X، جست‌وجوی Collection/فایل، API تصویر/ویدئو و API صوت.  
**مرز:** ابزارهای server-side ارائه‌دهنده با ابزارهای محلی EKTA متفاوت‌اند؛ داده‌های حساس نباید بدون سیاست انتقال داده ارسال شوند.  
**پیشنهاد EKTA:** Adapterهای جدا برای Text، Search، Image/Video و Voice و قرارداد مشترک Tool Call.  
**منابع:** https://grok.com/product/api ؛ https://docs.grok.com/developers/tools/overview

### 3.4 DeepSeek
**قابلیت‌های API مشاهده‌شده:** Tool Calls، JSON Output، Responses API و قالب‌های API سازگار اعلام‌شده در مستندات. مستندات فعلی مدل‌ها و نام نسخه‌ها را تغییرپذیر نشان می‌دهد؛ نام و نسخه باید هنگام اتصال pin شود.  
**مرز:** مدل‌های open-weight و سرویس API دو دارایی جدا هستند. شرایط مدل، وزن، API و داده آموزشی باید جداگانه بررسی شوند.  
**پیشنهاد EKTA:** Provider Adapter، تست conformance برای tool calls و ثبت نسخه دقیق مدل.  
**منابع:** https://api-docs.deepseek.com/quick_start/pricing/ ؛ https://api-docs.deepseek.com/guides/tool_calls/ ؛ https://api-docs.deepseek.com/api/create-response/

### 3.5 Gemini — Google
**قابلیت قابل بررسی در API:** Gemini Live برای مکالمه دوسویه صوتی/تصویری با تأخیر پایین؛ قابلیت‌های مدل و API از جمله function calling باید بر اساس نسخه و مدل انتخابی بررسی شود.  
**مرز:** Gemini App، Gemini API، AI Studio و Google Cloud/Agent Platform یک سطح محصول واحد نیستند.  
**پیشنهاد EKTA:** Adapterهای جدا برای Text، Vision، Audio/Live و Google Workspace connectors؛ رضایت و مجوز دسترسی به حساب‌ها صریح باشد.  
**منابع:** https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api ؛ https://ai.google.dev/gemini-api/docs

### 3.6 Devs.ai
**قابلیت‌های مستندشده:** ساخت Agent از مکالمه، Simple Mode یا Advanced Editor؛ تعریف دانش و ابزار؛ API functions و MCP server؛ اتصال GitHub از طریق Connector و مدیریت repository/issue/PR در محدوده مجوز داده‌شده.  
**پیشنهاد EKTA:** مطالعه الگوی Agent Builder و connector setup؛ رجیستری موازی ایجاد نشود. Adapterها باید به رجیستری موجود EKTA وصل شوند.  
**ریسک/کنترل:** GitHub token و مجوزهای Connector باید کمینه و قابل لغو باشند؛ عملیات نوشتن PR/Issue نیازمند policy و approval است.  
**منابع:** https://docs.devs.ai/docs/creatingagents ؛ https://docs.devs.ai/docs/mcp-servers/connectors/github ؛ https://docs.devs.ai/docs/gettingstarted

### 3.7 WorkBuddy — Tencent
**قابلیت‌های اعلام‌شده:** دریافت وظیفه با زبان طبیعی، برنامه‌ریزی و اجرای خودکار، اجرای چندوظیفه‌ای، دسترسی به پوشه‌های محلیِ مجاز و تولید اسناد، Spreadsheet و Presentation.  
**مدل مفهومی قابل استخراج:** Task Intake → Planner → Execution Queue/Workers → Authorized File Operations → Artifact Generation → Human Review.  
**پیشنهاد EKTA:** استخراج الگوی تحویل خروجی، صف کار، مدیریت موازی، وضعیت task و validator؛ این بازسازی معماری عمومی است نه ادعای دسترسی به سورس WorkBuddy.  
**منبع:** https://www.workbuddy.ai/docs/workbuddy/Quickstart

### 3.8 Vibe — تطبیق محتمل با Mistral AI
**شناسایی:** آیکون پیکسلی/رنگی و نام Vibe با اپ Vibe by Mistral سازگاری دارد؛ package ID نصب‌شده هنوز بررسی نشده است. وضعیت: PROBABLE, NOT DEVICE-VERIFIED.  
**قابلیت‌های اعلام‌شده:** Agent برای وظایف طولانی، پژوهش وب و اسناد داخلی، تحلیل Spreadsheet، استفاده از دانش متصل، ایمیل/چت/تقویم و تولید گزارش.  
**پیشنهاد EKTA:** ارزیابی به‌عنوان الگوی long-horizon task agent و context/tool aggregation؛ connector scope، retention و پلن لازم باید بررسی شود.  
**منابع:** https://play.google.com/store/apps/details?id=ai.mistral.chat ؛ https://mistral.ai/

### 3.9 Hermes Mobile — چند هویت متفاوت
**شناسایی:** نام و آیکون H برای تعیین ناشر کافی نیست. دست‌کم چند محصول هم‌نام وجود دارد:
- اپ رسمی Nous Research با شناسه فروشگاه ai.nousresearch.hermes.mobile؛ رابط موبایل برای Hermes Agent، مدیریت Agent، Skill، Plugin، MCP، مدل و اتصال به Cloud یا سرور شخصی.
- پروژه متن‌باز مستقل Hy4ri/hermes-mobile؛ کلاینت Android بومی که به Hermes Dashboard از طریق REST API و WebSocket متصل می‌شود.
- برنامه‌های مستقل دیگری نیز با نام Hermes Mobile/Leash وجود دارند؛ نباید با محصول Nous یکی فرض شوند.

**پیشنهاد EKTA:** package ID، نام ناشر، منبع نصب و لینک Privacy Policy را از App info ثبت کنید. اگر محصول Nous باشد، آن را به‌عنوان کنترل‌پنل Agent بررسی کنید؛ اگر کلاینت مستقل باشد، API compatibility و امنیت ارتباط با Dashboard جداگانه ممیزی شود.  
**منابع:** https://play.google.com/store/apps/details?id=ai.nousresearch.hermes.mobile ؛ https://github.com/NousResearch/hermes-agent ؛ https://github.com/Hy4ri/hermes-mobile ؛ https://f-droid.org/en/packages/com.m57.hermescontrol/

### 3.10 AndroidHarness
**مشخصات مخزن:** برنامه Native Android با Kotlin و Jetpack Compose؛ README از محیط کدنویسی موبایل، فایل، Bash، Git، Python، Node، مرورگر، تست، Subagents و امکان اجرای مدل محلی صحبت می‌کند. مخزن MIT را اعلام کرده است.  
**پیشنهاد EKTA:** کاندیدای اصلی برای مطالعه Mobile Coding Workbench. پیش از استفاده: بررسی commit/release، dependencies، مجوزهای Android، روش اجرای shell، Shizuku/ADB، sandboxing، network access و تست‌های امنیتی.  
**منبع:** https://github.com/Sanuu7/AndroidHarness

### 3.11 Notebook — احتمالاً NotebookLM
**شناسایی:** آیکون آبی و نام Notebook با NotebookLM سازگار است؛ package ID لازم است.  
**قابلیت‌های شناخته‌شده:** دفترهای مبتنی بر منابع واردشده و تولید Audio Overview از محتوای منابع؛ مستندات Google هشدار می‌دهد بعضی امکانات در اپ موبایل ممکن است محدود باشند.  
**پیشنهاد EKTA:** الگوی source-grounded research را بررسی کنید؛ ادعا باید به منبع و محدوده دقیق آن متصل شود و خلاصه بدون provenance پذیرفته نشود.  
**منابع:** https://notebooklm.google/ ؛ https://support.google.com/gemininotebook/answer/16212820

### 3.12 کلیپ‌کیبورد — هویت نامشخص
**شناسایی:** برچسب فارسی در تصویر خواناست، اما سازنده و package ID معلوم نیست. ممکن است Clipboard Manager، Keyboard/IME یا ترکیب هر دو باشد.  
**آزمون لازم:** package name، developer، ورودی‌های ذخیره‌شده، Accessibility Service، مجوز خواندن/نوشتن Clipboard، شبکه، backup و privacy policy.  
**الگوی مقایسه متن‌باز:** Copypus در F-Droid به‌عنوان Clipboard Manager برای متن، لینک، کد و تصویر معرفی شده است؛ این فقط یک جایگزین پژوهشی است و همان برنامه نصب‌شده فرض نمی‌شود.  
**منبع:** https://f-droid.org/en/packages/com.emilioaugust.copypus/

## 4. تفکیک اپلیکیشن، مدل، API و Agent

| لایه | نمونه | چیزی که باید در EKTA ثبت شود |
|---|---|---|
| Consumer App | ChatGPT, Claude, Gemini | نسخه، package ID، permissions، plan، UX |
| Model/API Provider | OpenAI, Anthropic, xAI, DeepSeek, Google | endpoint، مدل/نسخه، modalities، limits، terms |
| Agent Product | Vibe, WorkBuddy, Hermes | planner، memory، tools، task state، approvals |
| Agent Builder | Devs.ai | agent config، knowledge sources، connector، MCP |
| Mobile Runtime | AndroidHarness | filesystem، shell، Git، runtime، sandbox |
| Research Notebook | NotebookLM | source ingestion، citation، synthesis، export |
| Input Utility | Clipboard/Keyboard | capture policy، local storage، data sensitivity |

## 5. معماری پیشنهادی EKTA

**قانون معماری:** رجیستری جدید برای Agent، Plugin، Model یا Tool نسازید. رجیستری‌ها و authorityهای فعلی EKTA مرجع بمانند؛ این ممیزی فقط منابع و adapterهای پیشنهادی را به آن‌ها معرفی می‌کند.

جریان مفهومی:
1. Mobile Capture: تصویر، صوت، متن، فایل، لینک و clipboard.
2. Intake & Provenance: ثبت منبع، زمان، دستگاه، مجوز و checksum در صورت نیاز.
3. Context/Knowledge: اتصال به UCM، RAG، graph و taxonomy موجود.
4. Model Gateway: Adapterهای provider-neutral با قابلیت‌های provider-specific صریح.
5. Agent Orchestration: استفاده از Agent Ecosystem و Plugin Orchestration موجود.
6. Tool/Execution Broker: اجرای ابزار در sandbox، مجوز حداقلی، ثبت log و approval.
7. Artifact Delivery: اسناد، کد، patch، test report و داده ساختاریافته.
8. Validation: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.
9. Canonical Storage: ثبت نهایی در EKTA با provenance، license و status.

## 6. پروژه‌های متن‌باز برای ارزیابی

| پروژه | حوزه | ارزیابی مورد نیاز |
|---|---|---|
| https://github.com/Sanuu7/AndroidHarness | Mobile coding agent | مجوز MIT اعلام‌شده؛ امنیت و release بررسی شود |
| https://github.com/ggml-org/llama.cpp | استنتاج محلی GGUF | build target، Android، quantization، license |
| https://github.com/mlc-ai/mlc-llm | استنتاج موبایل/شتاب‌دهی | دستگاه‌های پشتیبانی‌شده و build reproducibility |
| https://github.com/pytorch/executorch | Edge inference | delegateها، Android backend، model support |
| https://github.com/modelcontextprotocol | استاندارد اتصال ابزار | transport، auth، trust boundary و schema |
| https://github.com/langchain-ai/langgraph | stateful agent workflows | persistence، recovery، human approval |
| https://github.com/NousResearch/hermes-agent | Agent و learning loop | ابزارها، حافظه، مجوزها، وابستگی‌ها |
| https://github.com/open-webui/open-webui | رابط مدل‌های محلی/ابری | deployment، auth، model adapters |
| https://github.com/n8n-io/n8n | اتوماسیون | مجوز، self-host، credential vault |
| https://github.com/FlowiseAI/Flowise | طراحی بصری جریان AI | امنیت اجرا، اتصال ابزار، export |

این‌ها کاندیدای تحقیق هستند؛ وجود لینک به معنای تأیید استفاده، vendor یا ادغام نیست. وضعیت license و version باید برای commit مشخص دوباره بررسی شود.

## 7. مدل‌های Hugging Face برای آزمایش

| مدل | کاربرد اولیه | وضعیت |
|---|---|---|
| https://huggingface.co/Qwen/Qwen3-0.6B-GGUF | آزمایش بسیار سبک و pipeline | candidate |
| https://huggingface.co/Qwen/Qwen3-8B-GGUF | مقایسه کیفیت/سرعت و reasoning | candidate |
| https://huggingface.co/Qwen/Qwen3-32B-GGUF | baseline قدرتمندتر برای سرور/PC | candidate؛ سنگین برای موبایل |
| https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | استدلال و مقایسه مدل distill | candidate |
| https://huggingface.co/deepseek-ai/DeepSeek-R1 | مرجع خانواده مدل استدلالی | مدل بزرگ؛ مناسب موبایل مستقیم نیست |

مدل Qwen3-32B-Q4_K_M در صفحه فایل Hugging Face با اندازه حدود 19.8 GB نمایش داده شده است؛ این نمونه نشان می‌دهد نام GGUF به معنی سبک بودن نیست. مدل باید بر اساس RAM آزاد، فضای ذخیره‌سازی، سرعت حافظه، CPU/GPU/NPU و طول Context انتخاب شود.

**سیاست EKTA:** مدل، tokenizer، config و dataset دارایی‌های مستقل‌اند. پیش از دریافت/توزیع باید شرایط هر کدام، checksum، revision و نیازمندی runtime ثبت شود. فایل وزن بزرگ در Git عادی قرار نگیرد.

## 8. امنیت، حریم خصوصی و کنترل دسترسی

1. Clipboard: امکان افشای رمز، token، شماره حساب، محتوای خصوصی و متن کپی‌شده وجود دارد؛ capture باید opt-in و قابل توقف باشد.
2. Accessibility: مجوز بسیار حساس است؛ فقط برای قابلیت ضروری، با شرح روشن و امکان خاموش‌کردن.
3. Shell/Filesystem: عامل کدنویسی باید در workspace محدود اجرا شود؛ دسترسی کل حافظه گوشی پیش‌فرض نباشد.
4. GitHub: توکن کمینه، دسترسی repository-scoped و approval برای push/merge/release.
5. MCP: سرور ناشناس یا tool description غیرقابل اعتماد نباید خودکار فعال شود.
6. Remote Agent: احراز هویت قوی، TLS، محدودیت شبکه، log و امکان revoke لازم است.
7. Model/API: داده حساس پیش از ارسال به provider باید طبقه‌بندی و policy آن بررسی شود.
8. Notifications: پیش‌نمایش اعلان نباید secret یا محتوای محرمانه را افشا کند.
9. Supply chain: dependency، release، checksum، امضا و آسیب‌پذیری‌ها بررسی شوند.
10. Human approval: عملیات برگشت‌ناپذیر، انتشار، حذف، پرداخت، firmware flash و کنترل سخت‌افزار به تأیید صریح نیاز دارند.

## 9. گردش کار مرجع: از ایده موبایلی تا قابلیت EKTA

CAPTURE → CLASSIFY → EXTRACT → RESEARCH → CROSS-CHECK → DESIGN → IMPLEMENT → TEST → REVIEW → REGISTER

نمونه: عکس یک برد الکترونیکی:
- ثبت تصویر و شناسه پرونده؛
- OCR و استخراج marking قطعات؛
- شناسایی احتمالی و جست‌وجوی دیتاشیت؛
- تأیید پایه‌ها و شرایط کاری از منبع معتبر؛
- طراحی تست کم‌خطر و ثبت تجهیزات؛
- تولید شماتیک/کد/گزارش؛
- اجرای تست فقط پس از review؛
- ذخیره فایل، منبع، نسخه و نتایج در EKTA.

## 10. برنامه اعتبارسنجی دستگاه

| آزمون | داده مورد نیاز | وضعیت |
|---|---|---|
| هویت برنامه | package ID، version، installer، developer | NOT RUN |
| Dual Apps | package IDs و Android user/profile | NOT RUN |
| Permissions | permission list و App Ops | NOT RUN |
| Network | domains، traffic policy، privacy policy | NOT RUN |
| Local storage | حجم، مسیرهای قابل مشاهده و retention | NOT RUN |
| Offline | رفتار airplane mode و مدل محلی | NOT RUN |
| Export | امکان export داده و پاک‌سازی | NOT RUN |
| Security | token scope، biometric، encryption، sandbox | NOT RUN |
| Performance | RAM، CPU، حرارت، battery، latency | NOT RUN |

داده‌های لازم از گوشی: Settings → Apps → هر برنامه → App info؛ نام بسته/نسخه/سازنده و صفحه Permissions. برای Dual Apps، صفحه تنظیمات Dual Apps و App info هر دو نسخه لازم است. هیچ credential، API key، token یا محتوای خصوصی ارسال نشود.

## 11. تصمیم‌های پیشنهادی

| تصمیم | پیشنهاد | وضعیت |
|---|---|---|
| حفظ استقلال از provider | adapter-based | PROPOSED |
| AndroidHarness به‌عنوان مرجع mobile coding | بررسی عمیق و آزمایش امنیتی | RESEARCHED |
| Hermes به‌عنوان کنترل‌پنل Agent | مشروط به تأیید هویت و self-host compatibility | PROPOSED |
| WorkBuddy/Vibe به‌عنوان الگوی task execution | استخراج pattern؛ نه وابستگی معماری | PROPOSED |
| NotebookLM برای پژوهش | ابزار مکمل؛ منبع canonical در EKTA | PROPOSED |
| اتصال clipboard به EKTA | فقط opt-in، فیلتر حساسیت و ذخیره محلی | BLOCKED تا شناسایی |
| انتخاب مدل محلی | benchmark روی سخت‌افزار واقعی | BLOCKED تا دریافت مشخصات |

## 12. منابع مرجع و تاریخ بررسی

منابع رسمی/اولیه بررسی‌شده در 2026-12-19:
- OpenAI developer: https://developers.openai.com/chatgpt
- Anthropic API: https://claude.com/platform/api
- xAI API: https://grok.com/product/api
- xAI tools: https://docs.grok.com/developers/tools/overview
- DeepSeek API: https://api-docs.deepseek.com/
- Gemini Live: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api
- Devs.ai Agent Builder: https://docs.devs.ai/docs/creatingagents
- Devs.ai GitHub connector: https://docs.devs.ai/docs/mcp-servers/connectors/github
- WorkBuddy: https://www.workbuddy.ai/docs/workbuddy/Quickstart
- AndroidHarness: https://github.com/Sanuu7/AndroidHarness
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Hermes Mobile (independent client): https://github.com/Hy4ri/hermes-mobile
- NotebookLM Audio Overview: https://support.google.com/gemininotebook/answer/16212820
- Copypus: https://f-droid.org/en/packages/com.emilioaugust.copypus/
- Qwen3 GGUF: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- DeepSeek R1: https://huggingface.co/deepseek-ai/DeepSeek-R1

## 13. وضعیت و گام بعدی

- [x] استخراج فهرست اولیه از تصویر
- [x] جست‌وجوی منابع رسمی و مخازن متن‌باز اولیه
- [x] تشخیص چند هویت محتمل Vibe و Hermes
- [x] تدوین معماری مفهومی و سیاست provenance
- [ ] تأیید package ID و نسخه تک‌تک برنامه‌ها
- [ ] ممیزی مجوزها و حریم خصوصی در دستگاه
- [ ] بررسی commit/release/license تمام مخازن کاندیدا
- [ ] benchmark مدل‌ها روی سخت‌افزار واقعی
- [ ] ساخت adapter prototype
- [ ] اجرای تست‌های امنیتی و آفلاین

**جمع‌بندی:** این سند یک ممیزی پژوهشی اولیه و قابل گسترش است. هیچ اپلیکیشنی هنوز از روی دستگاه شما به‌صورت عملیاتی ممیزی نشده و هیچ منبع خارجی در EKTA vendor یا اجرا نشده است. وضعیت هر قابلیت تا زمان آزمون، PROPOSED یا NOT RUN باقی می‌ماند.
