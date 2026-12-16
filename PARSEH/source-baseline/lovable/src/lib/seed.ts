import type { AtlasData, Concept, DomainId } from "./types";
import { domains } from "./domains";
import { sources } from "./sources";

interface SeedEntry {
  id: string;
  label: string;
  english: string;
  domain: DomainId;
  definition: string;
  domains?: DomainId[];
  transliteration?: string;
}

const entries: SeedEntry[] = [
  { id: "parseh", label: "پارسه", english: "Pārsa / PARSEH", transliteration: "Pārsa", domain: "history", domains: ["history", "language"], definition: "در فارسی باستان Pārsa نام پارسی، فارس و پارسه/تخت‌جمشید را می‌توان در زمینه‌های تاریخی متفاوت بررسی کرد؛ نام این محصول نیز «پارسه» است اما باید از معانی امروزین و خوانش‌های نامرتبط جدا شود." },
  { id: "flow", label: "جریان", english: "Flow", domain: "systems", domains: ["systems", "language"], definition: "تغییر یا انتقال پیوسته‌ای که می‌توان آن را در زمان، مکان یا یک سامانه دنبال کرد." },
  { id: "spring", label: "چشمه", english: "Spring", domain: "history", definition: "جایی که آب به‌طور طبیعی از زمین بیرون می‌آید؛ در روایت پارسه استعاره‌ای از آغاز یک مسیر معرفتی است." },
  { id: "source", label: "سرچشمه", english: "Source / Origin", domain: "language", domains: ["language", "systems"], definition: "آغاز یا مبدأ یک جریان؛ در پژوهش، منبعی که داده یا گزاره از آن قابل پیگیری است." },
  { id: "fluid", label: "روان", english: "Fluid / Fluent", domain: "language", definition: "چیزی که جریان دارد یا بدون لکنت و پیوسته پیش می‌رود؛ معنا به زمینه وابسته است." },
  { id: "running", label: "جاری", english: "Current / Running", domain: "systems", definition: "در حال جریان یا اجرا؛ در برابر متوقف یا منقطع." },
  { id: "informed", label: "در جریان", english: "Informed / In the loop", domain: "language", definition: "آگاه از روند و رویدادهای یک موضوع، نه لزوماً شاهد مستقیم همه جزئیات." },
  { id: "circulation", label: "گردش", english: "Circulation", domain: "systems", definition: "حرکت در مسیری که به آغاز بازمی‌گردد یا در یک مجموعه چرخه‌ای تکرار می‌شود." },
  { id: "work", label: "کار", english: "Work / Function", domain: "systems", domains: ["systems", "design"], definition: "کنش هدفمند برای تولید اثر، یا عملکردی که یک سامانه انجام می‌دهد." },
  { id: "code", label: "کد", english: "Code", domain: "computing", definition: "نظامی از نشانه‌ها و قواعد برای نمایش اطلاعات یا دستورهای قابل اجرا." },
  { id: "artifact", label: "آرتیفکت", english: "Artifact", domain: "history", domains: ["history", "design", "computing"], definition: "برآمده ساخت یا فعالیت انسانی: از شیء تاریخی تا خروجی نرم‌افزاری؛ معنای دقیق با رشته تغییر می‌کند." },
  { id: "thread", label: "ریسمان", english: "Thread / Cord", domain: "history", domains: ["history", "design"], definition: "رشته‌ای از الیاف تابیده یا پیچیده؛ برای پیوند، سنجش یا ساخت به‌کار می‌رود." },
  { id: "knot", label: "گره", english: "Knot", domain: "history", domains: ["history", "mathematics"], definition: "محل بسته‌شدن یا درهم‌رفتن رشته؛ در گراف به‌صورت استعاری گاهی گره را راس می‌نامند، اما این دو اصطلاح یکسان نیستند." },
  { id: "skein", label: "کلاف", english: "Skein", domain: "history", definition: "نخ یا ریسمان پیچیده‌شده به‌شکل یک بسته؛ استعاره‌ای رایج از پیچیدگی روابط در هم تنیده." },
  { id: "canvas", label: "کناف", english: "Coarse canvas", domain: "history", domains: ["history", "design"], definition: "نوعی پارچه درشت‌بافت؛ در این اطلس به‌عنوان مفهوم مادی، نه به‌عنوان بوم نرم‌افزاری ثبت شده است." },
  { id: "twist", label: "پیچ", english: "Twist / Screw", domain: "history", domains: ["history", "systems"], definition: "حرکت یا ساختار مارپیچ، و در معنایی دیگر قطعه اتصال؛ باید بافت معنا مشخص شود." },
  { id: "meander", label: "پیچ‌وتاب", english: "Meander", domain: "language", definition: "پیچش‌های پیاپی یک راه یا جریان؛ تغییر مسیر بدون دلالت ضروری به حرکت بی‌هدف." },
  { id: "path", label: "مسیر", english: "Path", domain: "systems", domains: ["systems", "mathematics"], definition: "توالی مکان‌ها، حالت‌ها یا راس‌ها که آغاز و پایان یک حرکت یا استدلال را پیوند می‌دهد." },
  { id: "map", label: "نقشه", english: "Map / Plan", domain: "design", domains: ["design", "mathematics"], definition: "نمایش انتخابی روابط مکانی یا ساختاری، یا طرحی برای ساخت؛ نقشه با خود قلمرو یکی نیست." },
  { id: "navigator", label: "مسیریاب", english: "Navigator", domain: "systems", definition: "ابزار یا روشی که با معیارهای معین مسیر میان نقطه‌ها را پیشنهاد یا ارزیابی می‌کند." },
  { id: "compass", label: "قطب‌نما", english: "Compass", domain: "history", domains: ["history", "systems"], definition: "ابزار تعیین جهت نسبت به قطب مغناطیسی؛ در طراحی می‌تواند استعاره‌ای از جهت‌یابی باشد." },
  { id: "criterion", label: "معیار", english: "Criterion / Standard", domain: "philosophy", domains: ["philosophy", "systems"], definition: "مبنایی صریح برای سنجش، مقایسه یا داوری؛ معیار را باید از ترجیح شخصی متمایز کرد." },
  { id: "deviation", label: "انحراف از معیار", english: "Deviation from standard", domain: "systems", domains: ["systems", "mathematics"], definition: "فاصله از مبنای توافق‌شده؛ این مفهوم با انحراف معیاری در آمار یکسان نیست." },
  { id: "banke", label: "بانکه", english: "Vessel / Banke", domain: "history", definition: "مدخلی برای بررسی واژه و کاربردهای ظرفی آن در بافت تاریخی؛ تعریف‌های فرهنگی باید همراه مدخل دقیق منبع خوانده شوند." },
  { id: "reservoir", label: "مخزن", english: "Reservoir", domain: "systems", definition: "ظرف یا بخشی از سامانه برای نگهداری و مهار یک ماده یا منبع." },
  { id: "processing", label: "پردازش", english: "Processing", domain: "computing", domains: ["computing", "systems"], definition: "دگرگونی ورودی به خروجی از راه عملیات مشخص و قابل توصیف." },
  { id: "process", label: "فرایند", english: "Process", domain: "systems", definition: "توالی کنش‌ها و حالت‌ها که در زمان رخ می‌دهد و ورودی‌ها را به پیامدها می‌رساند." },
  { id: "structure", label: "ساختار", english: "Structure", domain: "systems", definition: "چینش اجزا و روابط پایدار یا نسبتاً پایدار آن‌ها در یک کل." },
  { id: "architecture", label: "معماری", english: "Architecture", domain: "design", domains: ["design", "computing"], definition: "سازمان‌دهی کل، اجزا، مرزها و روابط؛ در بنا و نرم‌افزار تعریف‌های رشته‌ای متفاوت دارد." },
  { id: "engineering", label: "مهندسی", english: "Engineering", domain: "systems", definition: "طراحی و ساخت راه‌حل با قیدهای قابل سنجش، دانش فنی و مسئولیت درباره پیامدها." },
  { id: "design", label: "طراحی", english: "Design", domain: "design", definition: "شکل‌دادن آگاهانه به صورت، تعامل یا سامانه برای پاسخ به نیاز و قیدهای مشخص." },
  { id: "art", label: "هنر", english: "Art", domain: "design", definition: "کنش و آثاری که از راه صورت، مهارت و تجربه، معنا و ادراک می‌آفرینند یا دگرگون می‌کنند." },
  { id: "science-art", label: "علم و هنر", english: "Science & Art", domain: "philosophy", domains: ["philosophy", "design"], definition: "گفتمان تفکیک و پیوند دو شیوه شناخت و آفرینش؛ هم‌پوشانی روش‌ها به معنای یکسان‌بودن هدف‌ها نیست." },
  { id: "engineering-art", label: "مهندسی هنر", english: "Engineering Art", domain: "design", domains: ["design", "systems"], definition: "به‌کارگیری آگاهانه روش‌های فنی در ساخت اثر هنری، نه تقلیل هنر به مسئله فنی." },
  { id: "art-engineering", label: "هنر مهندسی", english: "Art of Engineering", domain: "systems", domains: ["systems", "design"], definition: "داوری، صورت‌بخشی و مهارت در تصمیم‌های مهندسی، در کنار محاسبه و راستی‌آزمایی." },
  { id: "science-industry", label: "علم در صنعت", english: "Science in Industry", domain: "systems", definition: "جریان روش‌ها و یافته‌های علمی به تولید، با واسطه پژوهش کاربردی و قیدهای واقعی." },
  { id: "industry-science", label: "صنعت در علم", english: "Industry in Science", domain: "history", domains: ["history", "systems"], definition: "نقش ابزار، سرمایه، تقاضا و سازمان صنعتی در جهت‌دهی به پژوهش و ساخت دانش." },
  { id: "math-art", label: "ریاضی در هنر", english: "Mathematics in Art", domain: "mathematics", domains: ["mathematics", "design"], definition: "استفاده از نسبت، هندسه، تقارن یا الگوریتم در ساخت و تحلیل صورت هنری." },
  { id: "art-math", label: "هنر در ریاضی", english: "Art in Mathematics", domain: "mathematics", domains: ["mathematics", "design"], definition: "تصویرسازی، زیبایی‌شناسی و خلاقیت در کشف و بیان ساختارهای ریاضی، بدون جایگزین‌کردن اثبات." },
  { id: "brain", label: "مغز", english: "Brain", domain: "cognition", definition: "اندام عصبی با شبکه‌های توزیع‌شده و برخی تخصص‌های کنارگزین؛ فعالیت شناختی را نمی‌توان به یک نیمکره مستقل فروکاست." },
  { id: "mind", label: "ذهن", english: "Mind", domain: "cognition", domains: ["cognition", "philosophy"], definition: "مفهومی برای تجربه، ادراک، حافظه و اندیشه؛ رابطه دقیق آن با مغز موضوع پژوهش و بحث فلسفی است." },
  { id: "logic", label: "منطق", english: "Logic", domain: "philosophy", domains: ["philosophy", "mathematics"], definition: "مطالعه ساختارهای استدلال و اعتبار نتیجه‌گیری، با صورت‌های صوری و غیرصوری." },
  { id: "logic-art", label: "ترکیب منطق و هنر", english: "Logic & Art", domain: "design", domains: ["design", "philosophy", "cognition"], definition: "هم‌نشینی روش استدلالی و صورت‌بخشی خلاق در یک فرایند؛ نه تقسیم افراد به «چپ‌مغز» و «راست‌مغز»." },
  { id: "proportions", label: "تناسبات", english: "Proportions", domain: "design", domains: ["design", "mathematics"], definition: "روابط کمی و ادراکی میان اجزای یک صورت؛ زیبایی را نمی‌توان به یک نسبت ثابت فروکاست." },
  { id: "experimental-art-sciences", label: "علوم هنری تجربی", english: "Experimental Art Sciences", domain: "design", domains: ["design", "cognition"], definition: "عنوان پیشنهادی برای پژوهش تجربه و صورت هنری با روش‌های تجربی؛ مرز رشته‌ای آن باید در هر پژوهش روشن شود." },
  { id: "network", label: "شبکه", english: "Network", domain: "systems", domains: ["systems", "computing"], definition: "مجموعه‌ای از گره‌ها و پیوندها که امکان تبادل، انتقال یا وابستگی میان اجزا را فراهم می‌کند." },
  { id: "direction", label: "جهت", english: "Direction", domain: "mathematics", domains: ["mathematics", "systems"], definition: "سوی حرکت یا نسبت مکانی؛ در بردار از مقدار و در روایت مسیر از مقصد متمایز است." },
  { id: "graph", label: "گراف", english: "Graph", domain: "mathematics", domains: ["mathematics", "computing"], definition: "ساختاری از راس‌ها و یال‌ها برای نمایش روابط؛ با نمودار آماری و نمودار دانش متمایز است." },
  { id: "vector", label: "بردار", english: "Vector", domain: "mathematics", definition: "عضوی از فضای برداری؛ در هندسه اغلب با مقدار و جهت و در یادگیری ماشین با نمایش عددی داده همراه است." },
  { id: "chart", label: "نمودار", english: "Chart / Diagram", domain: "mathematics", definition: "نمایش بصری داده یا رابطه؛ کاربرد عام آن را نباید با تعریف ریاضی گراف خلط کرد." },
  { id: "function", label: "تابع", english: "Function", domain: "mathematics", domains: ["mathematics", "computing"], definition: "نگاشتی که به هر ورودی از دامنه دقیقاً یک خروجی در هم‌دامنه نسبت می‌دهد." },
  { id: "knowledge-graph", label: "نمودار دانش", english: "Knowledge Graph", domain: "computing", definition: "گرافی معنادار که موجودیت‌ها و روابط آن‌ها را برای استدلال یا بازیابی دانش نمایش می‌دهد." },
  { id: "knowledge-tree", label: "درخت دانش", english: "Knowledge Tree", domain: "computing", definition: "نمایش سلسله‌مراتبی مفاهیم؛ می‌تواند بخشی از یک گراف باشد اما همه روابط میان‌رشته‌ای را نمایش نمی‌دهد." },
  { id: "ontology", label: "هستی‌شناسی / انتولوژی", english: "Ontology", domain: "philosophy", domains: ["philosophy", "computing"], definition: "در فلسفه پرسش از هستی؛ در علوم اطلاعات مدل صریح و صوری مفاهیم و روابط یک قلمرو." },
  { id: "taxonomy", label: "رده‌بندی", english: "Taxonomy", domain: "computing", domains: ["computing", "philosophy"], definition: "نظام طبقه‌بندی و سلسله‌مراتب برای سازمان‌دهی مفاهیم یا موجودیت‌ها." },
  { id: "lexicon", label: "واژگان", english: "Lexicon", domain: "language", definition: "مجموعه واژه‌ها و دانش واژگانی یک زبان یا قلمرو، با ساختاری غنی‌تر از فهرست ساده اصطلاح‌ها." },
  { id: "glossary", label: "واژه‌نامه تخصصی", english: "Glossary", domain: "language", definition: "فهرست اصطلاح‌ها و تعریف‌های کوتاه در یک موضوع یا متن مشخص." },
  { id: "encyclopedia", label: "دانشنامه", english: "Encyclopedia", domain: "history", domains: ["history", "philosophy"], definition: "گردآوری سازمان‌یافته شرح‌های دانشی در یک قلمرو یا قلمروهای گوناگون." },
  { id: "atlas", label: "اطلس", english: "Atlas", domain: "design", domains: ["design", "computing"], definition: "مجموعه سازمان‌یافته نقشه‌ها؛ در پارسه استعاره‌ای از نمایش قابل پیمایش روابط معرفتی." },
  { id: "epistemology", label: "معرفت‌شناسی", english: "Epistemology", domain: "philosophy", definition: "پژوهش درباره معرفت، باور موجه، شهود، شک و منابع توجیه." },
  { id: "semantics", label: "معنا‌شناسی", english: "Semantics", domain: "language", definition: "مطالعه معنا در زبان یا نظام‌های صوری، جدا از صرف شکل نشانه‌ها." },
  { id: "semiotics", label: "نشانه‌شناسی", english: "Semiotics", domain: "language", domains: ["language", "design"], definition: "مطالعه نشانه‌ها، کاربرد و تفسیر آن‌ها در نظام‌های ارتباطی و فرهنگی." },
  { id: "etymology", label: "ریشه‌شناسی", english: "Etymology", domain: "language", definition: "پژوهش مستند در تاریخ واژه و تحول صورت و معنای آن؛ شباهت آوایی به‌تنهایی شواهد کافی نیست." },
  { id: "morphology", label: "صرف و ریخت‌شناسی", english: "Morphology", domain: "language", definition: "مطالعه ساختار درونی واژه‌ها و سازوکار ساخت و تصریف آن‌ها؛ با زیست‌شناختی ریخت نیز معنای جدا دارد." },
  { id: "graph-theory", label: "نظریه گراف", english: "Graph Theory", domain: "mathematics", definition: "شاخه‌ای از ریاضیات که ویژگی‌ها و ساختارهای گراف را مستقل از شکل ترسیم آن بررسی می‌کند." },
  { id: "topology", label: "توپولوژی", english: "Topology", domain: "mathematics", definition: "مطالعه ویژگی‌های فضا که در پیوستگی و تغییرشکل پیوسته حفظ می‌شوند؛ با نقشه یکسان نیست." },
  { id: "systems-theory", label: "نظریه سیستم‌ها", english: "Systems Theory", domain: "systems", definition: "چارچوبی برای بررسی کل، مرز، ورودی، خروجی و تعامل اجزای یک سامانه." },
  { id: "control-theory", label: "نظریه کنترل", english: "Control Theory", domain: "systems", definition: "مطالعه چگونگی هدایت رفتار سامانه با ورودی، بازخورد و معیار عملکرد." },
  { id: "process-engineering", label: "مهندسی فرایند", english: "Process Engineering", domain: "systems", definition: "طراحی، اندازه‌گیری و بهبود تبدیل‌های پیوسته یا مرحله‌ای در سامانه‌های فنی." },
  { id: "information-architecture", label: "معماری اطلاعات", english: "Information Architecture", domain: "computing", domains: ["computing", "design"], definition: "سازمان‌دهی، نام‌گذاری و پیمایش اطلاعات برای یافتن و فهمیدن بهتر." },
  { id: "data-lineage", label: "تبار داده", english: "Data Lineage", domain: "computing", definition: "سند مسیر داده از منشأ تا تبدیل‌ها و مصرف، برای اعتبارسنجی و پیگیری خطا." },
  { id: "knowledge-representation", label: "بازنمایی دانش", english: "Knowledge Representation", domain: "computing", domains: ["computing", "philosophy"], definition: "روش‌های صورت‌بندی دانش به‌گونه‌ای که ماشین یا انسان بتواند از آن استنتاج و بازیابی کند." },
  { id: "vector-spaces", label: "فضاهای برداری", english: "Vector Spaces", domain: "mathematics", definition: "ساختارهای جمع و ضرب اسکالر بردارها؛ در بازنمایی معنایی می‌توانند مبنای فاصله و شباهت باشند." },
  { id: "statistics", label: "آمار", english: "Statistics", domain: "mathematics", definition: "گردآوری، توصیف و استنباط از داده‌ها با توجه صریح به عدم قطعیت." },
  { id: "standard-deviation", label: "انحراف معیاری", english: "Standard Deviation", domain: "mathematics", definition: "ریشه دوم واریانس و سنجه پراکندگی داده‌ها؛ با «انحراف از معیار» به معنای کیفی یکسان نیست." },
  { id: "navigation", label: "ناوبری", english: "Navigation", domain: "systems", definition: "تعیین موقعیت و انتخاب مسیر برای رسیدن به مقصد، در فضای فیزیکی یا اطلاعاتی." },
  { id: "cartography", label: "نقشه‌نگاری", english: "Cartography", domain: "design", domains: ["design", "history"], definition: "دانش و هنر ساخت نقشه با انتخاب مقیاس، برجستگی، نشانه و هدف مخاطب." },
  { id: "cognitive-science", label: "علوم شناختی", english: "Cognitive Science", domain: "cognition", definition: "پژوهش میان‌رشته‌ای درباره ذهن و شناخت با پیوند روان‌شناسی، زبان‌شناسی، رایانش و عصب‌شناسی." },
  { id: "aesthetics", label: "زیبایی‌شناسی", english: "Aesthetics", domain: "philosophy", domains: ["philosophy", "design"], definition: "بحث فلسفی درباره تجربه زیبایی، هنر، داوری و صورت." },
  { id: "design-science", label: "دانش طراحی", english: "Design Science", domain: "design", definition: "پژوهش روشمند درباره ساخت مصنوعات و ارزیابی چگونگی حل مسئله با طراحی." },
  { id: "craft", label: "صنعت‌گرایی / هنر دست", english: "Craft / Craftsmanship", domain: "design", domains: ["design", "history"], definition: "مهارت ساخت با توجه هم‌زمان به ماده، روش، دقت و صورت؛ مرز آن با صنعت و هنر تاریخی و بافت‌مند است." },
  { id: "cybernetics", label: "سیبرنتیک", english: "Cybernetics", domain: "systems", definition: "مطالعه کنترل، ارتباط و بازخورد در سامانه‌های زنده، ماشینی و اجتماعی." },
];

const specific: Record<string, Partial<Concept>> = {
  parseh: {
    sourceIds: ["iranica-persepolis", "iranica-fars", "dej-old-persian", "moein-parseh", "persian-etymology"],
    history: [
      { text: "ایرانیکا پارسه را با مجموعه تخت‌جمشید و نام شهر پارسه مرتبط معرفی می‌کند؛ فارس را نیز باید در زمینه تاریخی جدا از نام امروزین این نرم‌افزار خواند.", evidence: "attested", confidence: "high", sourceIds: ["iranica-persepolis", "iranica-fars"] },
      { text: "ریشه نهایی نام باستانی در این مدخل قطعی اعلام نمی‌شود. پیشنهادهای موجود نیازمند بررسی مستقیم شواهد زبانی‌اند و شباهت واژه‌ها مجوز پیوند ریشه‌ای نیست.", evidence: "hypothesis", confidence: "uncertain", sourceIds: ["dej-old-persian", "persian-etymology"] },
      { text: "نام PARSEH برای این محصول یک انتخاب برند است و ادعا نمی‌کند معنای «اطلس دانش» در فارسی باستان بوده است.", evidence: "metaphor", confidence: "high", sourceIds: ["parseh-method"] },
    ],
    synonyms: ["Pārsa", "پارسه (تخت‌جمشید، در زمینه تاریخی)"],
    antonyms: [], featured: true,
    distinctions: [{ otherId: "atlas", text: "پارسه نام تاریخی و نام این محصول است؛ اطلس یک قالب سازمان‌دهی دانش." }, { otherId: "artifact", text: "تخت‌جمشید محوطه و آثار مادی است؛ PARSEH یک سامانه نرم‌افزاری نو." }],
    examples: ["در متن تاریخی، نوشتن Pārsa همراه مقطع و نوع کاربرد لازم است.", "در رابط محصول، پارسه نام سامانه اطلس معنایی است."],
    applications: ["تمرین تفکیک نام مکان، قوم، زبان و برند.", "نمایش این‌که نام‌گذاری محصول دلیل ریشه‌شناختی نیست."],
  },
  brain: {
    sourceIds: ["nielsen-lateralization"], featured: true,
    history: [{ text: "پژوهش نیلسن و همکاران (۲۰۱۳) تخصص برخی شبکه‌ها را نشان داد، اما ترجیح کلی شبکه چپ یا راست در افراد برای توجیه تیپ‌های شخصیتی پیدا نکرد.", evidence: "attested", confidence: "high", sourceIds: ["nielsen-lateralization"] }],
    distinctions: [{ otherId: "mind", text: "مغز اندام زیستی است؛ ذهن مقوله‌ای شناختی و فلسفی و نباید بدون توضیح با مغز مساوی گذاشته شود." }, { otherId: "logic-art", text: "همکاری منطق و هنر به دو نیمکره مستقل شخصیتی اشاره ندارد." }],
    examples: ["زبان اغلب کنارگیری چپ دارد، ولی پردازش آن به شبکه‌های توزیع‌شده نیز وابسته است."],
    applications: ["خوانش انتقادی ادعاهای آموزشی درباره «مغز راست» و «مغز چپ»."],
  },
  "logic-art": { sourceIds: ["nielsen-lateralization"], history: [{ text: "این ترکیب یک چارچوب طراحی و آموزش است، نه مدل عصب‌شناختی دو سیستم مستقل منطق و خلاقیت.", evidence: "interpretation", confidence: "high", sourceIds: ["nielsen-lateralization", "parseh-method"] }] },
  knot: { sourceIds: ["dehkhoda-knot"], history: [{ text: "مدخل فرهنگ دهخدا مبنای بررسی معنای واژه است؛ تشبیه گره به راس گراف صرفاً نگاشت آموزشی این پروژه است.", evidence: "interpretation", confidence: "medium", sourceIds: ["dehkhoda-knot", "parseh-method"] }] },
  graph: { sourceIds: ["graph-theory"], featured: true, history: [{ text: "در نظریه گراف، راس‌ها و یال‌ها مفاهیم اصلی‌اند؛ مکان رسم‌شده راس در صفحه بخشی از تعریف گراف نیست.", evidence: "attested", confidence: "high", sourceIds: ["graph-theory"] }] },
  "knowledge-graph": { sourceIds: ["w3c-semantics", "graph-theory"], history: [{ text: "گراف داده می‌تواند نام‌ها را به موجودیت‌ها و روابط پیوند دهد؛ معنای دقیق هر یال باید در الگوی داده مشخص باشد.", evidence: "attested", confidence: "high", sourceIds: ["w3c-semantics"] }] },
  deviation: { distinctions: [{ otherId: "standard-deviation", text: "انحراف از معیار فاصله از یک استاندارد است؛ انحراف معیاری سنجه ریاضی پراکندگی داده‌هاست." }] },
  "standard-deviation": { distinctions: [{ otherId: "deviation", text: "این یک کمیت آماری با فرمول مشخص است، نه هر نوع فاصله از هنجار." }] },
  "engineering-art": { distinctions: [{ otherId: "art-engineering", text: "تاکید نخست بر اثر هنری و ابزار فنی آن است؛ هنر مهندسی بر داوری و صورت در خود فرایند مهندسی تاکید دارد." }] },
  "art-engineering": { distinctions: [{ otherId: "engineering-art", text: "این مدخل بر شیوه انجام مهندسی تمرکز دارد، نه صرفاً مهندسیِ ساخت یک اثر هنری." }] },
  flow: { distinctions: [{ otherId: "circulation", text: "جریان لزوماً به آغاز بازنمی‌گردد؛ گردش به چرخه یا بازگشت اشاره دارد." }, { otherId: "process", text: "جریان انتقال یا تغییر را توصیف می‌کند؛ فرایند توالی کنش‌ها و حالت‌ها را." }] },
  "knowledge-tree": { distinctions: [{ otherId: "knowledge-graph", text: "درخت یک والد‌محور و بدون دور است؛ گراف دانش می‌تواند چند نوع رابطه و مسیرهای متقاطع داشته باشد." }] },
  map: { distinctions: [{ otherId: "path", text: "نقشه نمایشی از قلمرو و روابط است؛ مسیر یک توالی انتخاب‌شده در آن قلمرو." }] },
  taxonomy: { distinctions: [{ otherId: "ontology", text: "رده‌بندی عمدتاً سلسله‌مراتب است؛ انتولوژی انواع رابطه و قواعد معنایی بیشتری را صریح می‌کند." }] },
};

export const concepts: Concept[] = entries.map((entry): Concept => ({
  ...entry,
  domains: entry.domains ?? [entry.domain],
  domainDefinitions: [{ domain: "تعریف پایه", text: entry.definition }, ...(entry.domains?.length ? [{ domain: "خوانش میان‌رشته‌ای", text: "معنا در هر رشته با روش و کاربرد آن رشته مشخص می‌شود؛ این مدخل معادل‌سازی بی‌قید میان کاربردها نمی‌کند." }] : [])],
  history: [{ text: "این مدخل اولیه برای ناوبری و یادگیری تدوین شده است. گسترش تاریخ و ریشه واژه نیازمند افزودن شواهد مستقل و بررسی متن منابع است.", evidence: "interpretation", confidence: "medium", sourceIds: ["parseh-method"] }],
  synonyms: [], antonyms: [], distinctions: [],
  examples: [`«${entry.label}» را می‌توان در یک جمله با بافت مشخص به‌کار برد و معنای آن را با تعریف بالا سنجید.`],
  applications: ["ساخت یک مدخل مفهومی دقیق و پیوند دادن آن به موضوع‌های نزدیک."],
  sourceIds: ["parseh-method"],
  changes: [{ id: `${entry.id}-seed`, date: "2026-12-16", status: "seeded", note: "مدخل اولیه با تفکیک تعریف، یادداشت و وضعیت شواهد ثبت شد." }],
  ...specific[entry.id],
}));

const flowChain = ["source", "spring", "flow", "processing", "process", "structure", "architecture", "systems-theory", "artifact"];
const pairs: [string, string, string][] = [
  ...flowChain.slice(0, -1).map((from, index) => [from, flowChain[index + 1] ?? "artifact", "flow"] as [string, string, string]),
  ["flow", "fluid", "related"], ["flow", "running", "related"], ["informed", "flow", "metaphor"], ["circulation", "flow", "related"],
  ["thread", "knot", "related"], ["knot", "skein", "related"], ["canvas", "thread", "related"], ["twist", "thread", "related"], ["meander", "path", "metaphor"],
  ["path", "map", "related"], ["navigator", "navigation", "broader"], ["compass", "navigation", "related"], ["criterion", "deviation", "contrast"], ["deviation", "standard-deviation", "contrast"],
  ["banke", "reservoir", "related"], ["reservoir", "source", "contrast"], ["code", "processing", "related"], ["work", "process", "related"],
  ["engineering", "design", "related"], ["art", "design", "related"], ["science-art", "art", "related"], ["science-art", "epistemology", "related"],
  ["engineering-art", "engineering", "related"], ["engineering-art", "art", "related"], ["art-engineering", "engineering", "related"], ["art-engineering", "craft", "related"],
  ["science-industry", "engineering", "related"], ["industry-science", "epistemology", "related"], ["math-art", "proportions", "related"], ["art-math", "aesthetics", "related"],
  ["brain", "mind", "related"], ["mind", "cognitive-science", "broader"], ["logic", "logic-art", "related"], ["art", "logic-art", "related"], ["brain", "logic-art", "contrast"],
  ["proportions", "experimental-art-sciences", "related"], ["aesthetics", "experimental-art-sciences", "related"],
  ["network", "graph", "broader"], ["direction", "vector", "related"], ["chart", "graph", "contrast"], ["function", "graph", "related"], ["knowledge-graph", "graph", "broader"], ["knowledge-tree", "graph", "broader"],
  ["ontology", "knowledge-representation", "related"], ["taxonomy", "ontology", "related"], ["lexicon", "glossary", "related"], ["encyclopedia", "atlas", "related"], ["semantics", "semiotics", "related"], ["etymology", "morphology", "related"],
  ["graph-theory", "topology", "related"], ["systems-theory", "cybernetics", "related"], ["control-theory", "cybernetics", "related"], ["process-engineering", "process", "broader"],
  ["information-architecture", "taxonomy", "related"], ["data-lineage", "source", "metaphor"], ["vector-spaces", "vector", "broader"], ["statistics", "standard-deviation", "related"],
  ["cartography", "map", "related"], ["design-science", "design", "broader"], ["craft", "artifact", "related"], ["parseh", "atlas", "metaphor"], ["parseh", "etymology", "related"],
];

export const relations = pairs.map(([source, target, kind], index) => ({
  id: `relation-${index + 1}`, source, target, kind: kind as "related" | "broader" | "contrast" | "flow" | "metaphor",
  label: kind === "flow" ? "گام در روایت پیشنهادی" : kind === "contrast" ? "تمایز" : kind === "broader" ? "پیوند سلسله‌مراتبی" : kind === "metaphor" ? "استعاره پروژه" : "پیوند مفهومی",
  evidence: kind === "metaphor" || kind === "flow" ? "metaphor" as const : kind === "broader" || kind === "contrast" ? "interpretation" as const : "interpretation" as const,
}));

const cardConcepts = ["parseh", "flow", "source", "thread", "knot", "path", "map", "criterion", "deviation", "standard-deviation", "processing", "process", "structure", "architecture", "engineering", "design", "art", "brain", "logic", "graph", "vector", "knowledge-graph", "knowledge-tree", "ontology", "taxonomy", "semantics", "etymology", "data-lineage", "craft", "artifact"];
export const flashcards = cardConcepts.map((id, index) => {
  const concept = concepts.find((item) => item.id === id)!;
  return { id: `card-${index + 1}`, front: `${concept.label} را در یک جمله دقیق تعریف کن.`, back: concept.definition, conceptId: id };
});

export const seedAtlas: AtlasData = { version: 1, concepts, relations, sources, domains, flashcards };