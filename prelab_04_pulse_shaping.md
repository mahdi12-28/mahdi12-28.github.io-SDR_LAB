# پیش‌گزارش آزمایش چهارم: شکل‌دهی پالس و فیلتر منطبق

آزمایشگاه رادیو نرم‌افزار (SDR) — دانشکده مهندسی برق

## تکلیف ۱ — خلاصهٔ یک‌صفحه‌ای

در مدولاسیون BPSK هر بیت به یکی از دو نماد $+1$ و $-1$ نگاشت می‌شود. ساده‌ترین روش ارسال این نمادها استفاده از پالس مستطیلی به مدت $T_s$ است. این پالس در حوزهٔ فرکانس طیفی از نوع سینک دارد. دامنهٔ لوب‌های جانبی آن تقریباً با $1/|f|$ کاهش می‌یابد و اولین لوب جانبی حدود ۱۳ دسی‌بل پایین‌تر از قله است. در نتیجه بخش قابل‌توجهی از طیف خارج از باند اصلی قرار می‌گیرد و ممکن است در کانال‌های مجاور تداخل ایجاد کند. از طرفی، محدود کردن طیف با یک فیلتر پایین‌گذر دلخواه باعث کشیده شدن پالس در زمان و هم‌پوشانی نمادهای متوالی می‌شود. اگر سهم نمادهای مجاور در لحظهٔ تصمیم‌گیری صفر نباشد، تداخل بین نمادها (ISI) به وجود می‌آید. شکل‌دهی پالس با انتخاب مناسب شکل موج، این دو مشکل یعنی مصرف زیاد پهنای باند و ISI را هم‌زمان برطرف می‌کند (در مدل ایده‌آل و در لحظه‌های درست نمونه‌برداری).

معیار نایکوئیست بیان می‌کند که اگر پاسخ پالسی کل سیستم، شامل فرستنده، کانال و گیرنده، را با $h(t)$ نشان دهیم و بهرهٔ آن را نرمال کنیم، باید در لحظهٔ مربوط به خود نماد برابر یک و در تمام مضرب‌های غیرصفر دورهٔ نماد برابر صفر باشد:

$$
h(nT_s)=\begin{cases}1&n=0\\0&n\ne0\end{cases}
$$

بنابراین، هم‌پوشانی پالس‌ها در فاصلهٔ بین نمونه‌ها لزوماً مشکل‌ساز نیست؛ کافی است در لحظهٔ نمونه‌برداری، اثر نمادهای دیگر حذف شود. پالس سینک کمترین پهنای باند نظری را دارد، اما دنباله‌های زمانی آن آهسته میرا می‌شوند و نسبت به خطای زمان‌بندی حساس است. پالس کسینوس بالارفته (RC) با نرم کردن لبهٔ طیف، بین پهنای باند و رفتار زمانی مصالحه ایجاد می‌کند. ضریب رول‌آف $\alpha$ بین صفر و یک است و پهنای باند اشغالی RF از رابطهٔ $B_{\mathrm{RF}}=(1+\alpha)R_s$ به دست می‌آید. رول‌آف کوچک‌تر بازده طیفی را افزایش می‌دهد، ولی معمولاً به فیلتر طولانی‌تر و زمان‌بندی دقیق‌تر نیاز دارد. رول‌آف بزرگ‌تر دنباله‌های پالس را در عمل سریع‌تر مهار می‌کند و بازیابی نمادها را در برابر خطای زمان‌بندی مقاوم‌تر می‌سازد.

در گیرنده علاوه بر حذف ISI، باید اثر نویز نیز کاهش یابد. در کانال بدون اعوجاج و با نویز سفید جمع‌شونده (AWGN)، فیلتر منطبق با پالس دریافتی، نسبت سیگنال به نویز را در لحظهٔ تصمیم بیشینه می‌کند. برای دستیابی هم‌زمان به این ویژگی و معیار نایکوئیست، پاسخ فرکانسی RC بین دو فیلتر ریشهٔ دوم کسینوس بالارفته (RRC) تقسیم می‌شود؛ یکی در فرستنده و دیگری در گیرنده. حاصل ضرب پاسخ فرکانسی دو فیلتر برابر پاسخ RC است. به این ترتیب، فرستنده طیف را محدود می‌کند و گیرنده پس از فیلتر منطبق، در شرایط ایده‌آل نمونه‌های بدون ISI با بهترین SNR ممکن را به دست می‌آورد. در پیاده‌سازی واقعی، طول محدود فیلتر، نویز و خطای هم‌زمانی ممکن است بازشدگی نمودار چشمی را کاهش دهند.

## تکلیف ۲ — پرسش‌های نظری

### ۱. معیار نایکوئیست برای پالس RC و RRC

پاسخ ضربهٔ کسینوس بالارفته، مطابق رابطهٔ (۴) جزوهٔ مبانی نظری، به صورت زیر است:

$$
h_{\mathrm{RC}}(t)=\underbrace{\frac{\sin(\pi t/T_s)}{\pi t/T_s}}_{\operatorname{sinc}(t/T_s)}\frac{\cos(\pi\alpha t/T_s)}{1-(2\alpha t/T_s)^2},\qquad 0\leq\alpha\leq1.
$$

با قرار دادن $t=nT_s$ داریم:

$$
h_{\mathrm{RC}}(nT_s)=\frac{\sin(\pi n)}{\pi n}\frac{\cos(\pi\alpha n)}{1-4\alpha^2n^2}.
$$

برای $n\in\mathbb{Z}\setminus\{0\}$ و $2\alpha |n|\ne1$، صورت کسر اول صفر و مخرج‌ها غیرصفر هستند؛ بنابراین $h_{\mathrm{RC}}(nT_s)=0$. در مبدأ نیز با استفاده از حد سینک داریم $h_{\mathrm{RC}}(0)=1$.

**حالت حدی:** اگر $\alpha>0$ و $t/T_s=\pm1/(2\alpha)$، کسر دوم به فرم مبهم صفر بر صفر تبدیل می‌شود. با تعریف $u=t/T_s$ و استفاده از قاعدهٔ لوپیتال:

$$
\lim_{u\to\pm1/(2\alpha)}\frac{\cos(\pi\alpha u)}{1-4\alpha^2u^2}=\frac{\pi}{4}.
$$

پس مقدار پیوستهٔ پالس در این نقاط برابر است با

$$
h_{\mathrm{RC}}\!\left(\pm\frac{T_s}{2\alpha}\right)=\frac{\pi}{4}\operatorname{sinc}\!\left(\frac{1}{2\alpha}\right).
$$

اگر این نقطه یکی از مضرب‌های صحیح غیرصفر $T_s$ باشد، مقدار سینک صفر است؛ بنابراین شرط نایکوئیست همچنان برقرار است. در حالت $\alpha=0$ نیز پاسخ RC به سینک تبدیل می‌شود و شرط مستقیماً برقرار است. در نتیجه برای تمام $0\leq\alpha\leq1$ داریم:

$$
\boxed{h_{\mathrm{RC}}(nT_s)=\delta[n]}
$$

که در آن $\delta[n]$ دلتای کرونکر است. اگر نمادهای BPSK را با $a_k\in\{-1,+1\}$ نشان دهیم، خروجی بدون نویز پس از فیلتر گیرنده برابر است با

$$
y(t)=\sum_k a_k h_{\mathrm{RC}}(t-kT_s),\qquad y(mT_s)=a_m.
$$

**چرا RRC به‌تنهایی کافی نیست؟** ریشهٔ دوم در حوزهٔ فرکانس گرفته می‌شود، نه در حوزهٔ زمان:

$$
H_{\mathrm{RRC}}(f)=\sqrt{H_{\mathrm{RC}}(f)}.
$$

در ناحیهٔ گذار، دو نسخهٔ مجاور پاسخ RC مکمل یکدیگرند. اگر مقادیر نرمال‌شدهٔ آن‌ها $v$ و $1-v$ باشند، جمع آن‌ها یک است؛ اما بعد از ریشه‌گیری، $\sqrt v+\sqrt{1-v}>1$ برای $0<v<1$، در حالی که در لبه‌ها جمع برابر یک است. پس جمع نسخه‌های انتقال‌یافتهٔ طیف RRC با فاصلهٔ $R_s$ ثابت نیست و معیار فرکانسی نایکوئیست را برآورده نمی‌کند. هیچ ضریب بهرهٔ ثابتی نیز این تغییرات را حذف نمی‌کند.

با عبور از دو فیلتر RRC یکسان (و جبران تأخیر)، در کانال ایده‌آل داریم:

$$
H_{\mathrm{TX}}(f)H_{\mathrm{RX}}(f)=H_{\mathrm{RRC}}^2(f)=H_{\mathrm{RC}}(f).
$$

**نتیجه:** برای $\alpha>0$، یک فیلتر RRC عموماً به‌تنهایی پالسی بدون ISI ایجاد نمی‌کند؛ دو فیلتر در کنار هم شرط نایکوئیست را برقرار می‌کنند. استثنای حدی $\alpha=0$ است که RRC و RC پس از نرمال‌سازی، شکل طیفی مستطیلی و پاسخ زمانی سینک یکسان دارند.

### ۲. محاسبهٔ پهنای باند و بازده طیفی BPSK

نرخ نماد داده‌شده و دورهٔ متناظر آن عبارت‌اند از:

$$
R_s=100\ \mathrm{kBaud},\qquad T_s=\frac{1}{R_s}=10\ \mu\mathrm{s}.
$$

از رابطهٔ (۵) جزوه، پهنای باند یک‌طرفهٔ باند پایه $B_{\mathrm{bb}}$ و پهنای باند کل اشغالی RF به دست می‌آیند:

$$
B_{\mathrm{bb}}=\frac{(1+\alpha)R_s}{2},\qquad B_{\mathrm{RF}}=(1+\alpha)R_s.
$$

در BPSK هر نماد حامل یک بیت است؛ با صرف‌نظر از سربار و کدگذاری کانال، $R_b=R_s=100\ \mathrm{kbit/s}$ است. در نتیجه بازده طیفی برابر است با

$$
\eta=\frac{R_b}{B_{\mathrm{RF}}}=\frac{1}{1+\alpha}\quad[\mathrm{bit/s/Hz}].
$$

| ضریب رول‌آف | پهنای یک‌طرفهٔ باند پایه (kHz) | پهنای اشغالی RF (kHz) | بازده طیفی (bit/s/Hz) |
|:---:|:---:|:---:|:---:|
| 0.20 | 60 | 120 | 0.8333 |
| 0.35 | 67.5 | 135 | 0.7407 |
| 0.50 | 75 | 150 | 0.6667 |

برای نمونه، در حالت $\alpha=0.35$ داریم $B_{\mathrm{RF}}=1.35\times100=135\ \mathrm{kHz}$ و $\eta=100/135\approx0.7407\ \mathrm{bit/s/Hz}$.

**نتیجه:** در نرخ نماد ثابت، کاهش رول‌آف باعث کاهش پهنای اشغالی و افزایش بازده طیفی می‌شود. منظور از پهنای اشغالی در این محاسبات، گسترهٔ کامل طیف ایده‌آل طبق تعریف جزوه است، نه پهنای باند اندازه‌گیری‌شده با معیار ۹۹ درصد توان.

### ۳. اثبات بهینگی فیلتر منطبق با نامساوی کوشی–شوارز

فرض می‌کنیم ورودی گیرنده شامل یک پالس معلوم $g(t)$ با انرژی متناهی به‌همراه نویز سفید جمع‌شونده با چگالی طیفی توان دوطرفهٔ $N_0/2$ است:

$$
r(t)=g(t)+w(t),\qquad E_g=\int_{-\infty}^{\infty}|g(t)|^2\,dt.
$$

اگر پاسخ ضربهٔ یک فیلتر خطی تغییرناپذیر با زمان $h(t)$ باشد، مؤلفهٔ سیگنال در لحظهٔ نمونه‌برداری $T_0$ از کانولوشن به دست می‌آید:

$$
y_s(T_0)=\int_{-\infty}^{\infty} g(\tau)h(T_0-\tau)\,d\tau.
$$

توان متوسط نویز خروجی با استفاده از رابطهٔ پارسوال برابر است با

$$
\sigma_n^2=\frac{N_0}{2}\int_{-\infty}^{\infty}|H(f)|^2\,df=\frac{N_0}{2}\int_{-\infty}^{\infty}|h(t)|^2\,dt.
$$

در نتیجه SNR در لحظهٔ تصمیم برای هر فیلتر غیرصفر با انرژی متناهی برابر است با

$$
\mathrm{SNR}(T_0)=\frac{\left|\int g(\tau)h(T_0-\tau)\,d\tau\right|^2}{\frac{N_0}{2}\int |h(t)|^2\,dt}.
$$

طبق نامساوی کوشی–شوارز:

$$
\begin{aligned}
\left|\int g(\tau)h(T_0-\tau)\,d\tau\right|^2
&\leq \left(\int|g(\tau)|^2\,d\tau\right)\left(\int|h(T_0-\tau)|^2\,d\tau\right)\\
&=E_g\int|h(t)|^2\,dt.
\end{aligned}
$$

جای‌گذاری در رابطهٔ SNR نتیجه می‌دهد:

$$
\mathrm{SNR}(T_0)\leq\frac{E_g\int|h(t)|^2dt}{\frac{N_0}{2}\int|h(t)|^2dt}=\boxed{\frac{2E_g}{N_0}}.
$$

تساوی در کوشی–شوارز زمانی برقرار است که دو تابع متناسب باشند، یعنی

$$
h(t)=C\,g^*(T_0-t),\qquad C\ne0.
$$

علامت ستاره مزدوج مختلط را نشان می‌دهد. برای پالس حقیقی BPSK و با انتخاب $C=1$، همان رابطهٔ خواسته‌شده در دستور کار حاصل می‌شود:

$$
\boxed{h_{\mathrm{MF}}(t)=g(T_0-t)}.
$$

برای اطمینان، با این انتخاب $y_s(T_0)=E_g$ و $\sigma_n^2=N_0E_g/2$ است. بنابراین نسبت توان سیگنال به نویز دقیقاً برابر $E_g^2/(N_0E_g/2)=2E_g/N_0$ خواهد بود.

**نتیجه:** فیلتر منطبق در لحظهٔ مشخص تصمیم‌گیری، در حضور نویز سفید و برای پالس معلوم دریافتی، بیشترین SNR را بین فیلترهای خطی تغییرناپذیر با زمان ایجاد می‌کند. این اثبات برای یک پالس در نویز سفید است؛ حذف سهم سایر نمادها در زنجیرهٔ ارسال داده با شرط نایکوئیست تضمین می‌شود.

### ۴. خواندن نمودار چشمی

در این سؤال فاصلهٔ لحظه‌های مورد اشاره $10\ \mu\mathrm{s}$ است؛ بنابراین $T_s=10\ \mu\mathrm{s}$ و $R_s=100\ \mathrm{kBaud}$ است. پس از دو فیلتر RRC، پاسخ پالسی ایده‌آل کل سیستم از نوع RC بوده و شرط نایکوئیست را دارد. با فرض جبران تأخیر، نرمال بودن بهره و نبود نویز:

$$
y(t)=\sum_k a_k h_{\mathrm{RC}}(t-kT_s),\qquad a_k\in\{-1,+1\}.
$$

در لحظه‌های $t=0,T_s,2T_s$ فقط سهم نماد متناظر باقی می‌ماند:

$$
y(0)=a_0,\qquad y(T_s)=a_1,\qquad y(2T_s)=a_2.
$$

به همین علت در زمان‌های ۰، ۱۰ و ۲۰ میکروثانیه فقط دو سطح $+1$ و $-1$ مشاهده می‌شوند. در فاصلهٔ میان این لحظه‌ها، پاسخ پالس‌های مجاور الزاماً صفر نیست و با توجه به توالی بیت‌های ارسالی، به شکل سازنده یا مخرب با یکدیگر جمع می‌شوند. مثلاً گذار از $+1$ به $-1$ با ماندن در سطح $+1$ مسیر یکسانی ندارد. اثر نمادهای دورتر نیز می‌تواند مسیرهای بیشتری ایجاد کند. نمودار چشمی حاصل روی هم قرار دادن همین قطعه‌های زمانی است.

**نتیجه:** وجود مسیرهای متعدد بین لحظه‌های تصمیم طبیعی است و به معنای وجود ISI در لحظهٔ نمونه‌برداری صحیح نیست. بازشدگی عمودی چشم حاشیهٔ نویز و بازشدگی افقی آن تحمل خطای زمان‌بندی را نشان می‌دهد؛ در حالت واقعی نویز و طول محدود فیلتر باعث پراکندگی سطح‌ها می‌شوند.

### ۵. مقایسهٔ پهنای باند RC و RRC

در مقایسهٔ دو پالس با نرخ نماد و رول‌آف یکسان، پاسخ فرکانسی نرمال‌شدهٔ آن‌ها به صورت زیر مرتبط است:

$$
A_{\mathrm{RC}}(f)=\frac{H_{\mathrm{RC}}(f)}{T_s},\qquad A_{\mathrm{RRC}}(f)=\sqrt{A_{\mathrm{RC}}(f)}.
$$

هر دو در خارج از بازهٔ $|f|\leq(1+\alpha)R_s/2$ صفر هستند. پس پهنای باند نظری تا مرز صفر طیف برای هر دو یکسان است:

$$
\boxed{B_{\mathrm{RF,RC}}=B_{\mathrm{RF,RRC}}=(1+\alpha)R_s}.
$$

با این حال شکل طیف در ناحیهٔ گذار یکسان نیست. چون $0<A_{\mathrm{RC}}(f)<1$ در این ناحیه، داریم $A_{\mathrm{RRC}}(f)>A_{\mathrm{RC}}(f)$. بنابراین طیف دامنهٔ RRC در لبه‌ها بالاتر قرار می‌گیرد. برای مثال، در $|f|=R_s/2$ و $\alpha>0$، دامنهٔ نرمال RC برابر $1/2$ (حدود $-6.02\ \mathrm{dB}$) و دامنهٔ RRC برابر $1/\sqrt2$ (حدود $-3.01\ \mathrm{dB}$) است.

در نتیجه، اگر پهنای باند را بر اساس افت ۳ دسی‌بل یا درصد مشخصی از توان تعریف کنیم، RRC می‌تواند پهنای باند بیشتری داشته باشد. برای نمونه، پهنای یک‌طرفهٔ ۳ دسی‌بلی RRC برابر $R_s/2$ و برای RC برابر

$$
B_{3\mathrm{dB,RC}}=\frac{(1-\alpha)R_s}{2}+\frac{\alpha R_s}{\pi}\cos^{-1}(\sqrt2-1)
$$

است (با فرض افت دقیق نصف توان). در $\alpha=0.35$ و نرخ نماد $100\ \mathrm{kBaud}$، پهنای ۳ دسی‌بلی RRC و RC به‌ترتیب حدود ۵۰ و ۴۵٫۲۴ کیلوهرتز هستند، در حالی که مرز نظری هر دو ۶۷٫۵ کیلوهرتز است.

**نتیجه:** تفاوت شکل طیف برای اندازه‌گیری پهنای باند مؤثر و رعایت ماسک طیفی اهمیت دارد، اما در پهنای اشغالی نظری تعریف‌شده در جزوه تفاوتی وجود ندارد. دلیل اصلی انتخاب RRC در فرستنده و گیرنده، تحقق هم‌زمان فیلتر منطبق و پاسخ نایکوئیست در خروجی گیرنده است، نه تغییر پهنای باند نظری.

### ۶. تشخیص ضریب رول‌آف از روی طیف

طیف در باند پایه تا فرکانس $f_1=32.5\ \mathrm{kHz}$ تخت است و در $f_2=67.5\ \mathrm{kHz}$ به صفر می‌رسد. برای طیف RC یا RRC ایده‌آل، مرزهای ناحیهٔ گذار عبارت‌اند از

$$
f_1=\frac{(1-\alpha)R_s}{2},\qquad f_2=\frac{(1+\alpha)R_s}{2}.
$$

با کم کردن و جمع کردن دو رابطه داریم $f_2-f_1=\alpha R_s$ و $f_2+f_1=R_s$. بنابراین:

$$
\alpha=\frac{f_2-f_1}{f_2+f_1}=\frac{67.5-32.5}{67.5+32.5}=\frac{35}{100}=\boxed{0.35}.
$$

برای کنترل نتیجه، از مرز بالایی نیز داریم $\alpha=2f_2/R_s-1=1.35-1=0.35$. همچنین جمع دو مرز مثبت برابر ۱۰۰ کیلوهرتز است که با نرخ نماد داده‌شده سازگار است. پهنای باند دوطرفهٔ سیگنال برابر ۱۳۵ کیلوهرتز است.

**نتیجه:** ضریب رول‌آف سیگنال ۰٫۳۵ یا ۳۵ درصد است. عرض ناحیهٔ گذار در هر سمت طیف برابر ۳۵ کیلوهرتز است.

### ۷. انتخاب بهترین ضریب رول‌آف

یک مقدار بهینهٔ ثابت برای همهٔ سیستم‌ها وجود ندارد. انتخاب $\alpha$ به محدودیت‌های طراحی و مصالحه‌های زیر وابسته است:

| معیار طراحی | اثر کاهش رول‌آف | اثر افزایش رول‌آف |
|---|---|---|
| پهنای باند و بازده طیفی | باند باریک‌تر و بازده بیشتر | باند پهن‌تر و بازده کمتر |
| حساسیت به خطای زمان‌بندی | دنباله‌های طولانی‌تر و حساسیت بیشتر | معمولاً چشم افقی بازتر و تحمل بهتر خطای زمان‌بندی |
| طول فیلتر و هزینهٔ پردازش | برای کیفیت مشابه، ضرایب بیشتر و تأخیر بالاتر | امکان استفاده از فیلتر کوتاه‌تر |
| ISI باقی‌مانده و لوب‌های جانبی در فیلتر محدود | مهار دنباله‌ها و رسیدن به ماسک طیفی دشوارتر | معمولاً خطای ناشی از کوتاه‌سازی کمتر |
| PAPR و خطی بودن تقویت‌کننده | هم‌پوشانی بیشتر دنباله‌ها می‌تواند قله‌های بلندتری بسازد | غالباً قله‌ها کنترل‌پذیرترند؛ مقدار دقیق به توالی نمادها، طول فیلتر و شکل موج وابسته است |

معیار PAPR (نسبت قله به میانگین توان) نیز از رابطهٔ زیر به دست می‌آید:

$$
\mathrm{PAPR}=\frac{\max_t |x(t)|^2}{\mathbb{E}[|x(t)|^2]}.
$$

PAPR بالاتر به حاشیهٔ بیشتری برای تقویت‌کنندهٔ فرستنده نیاز دارد تا قله‌ها وارد ناحیهٔ اشباع نشوند و بازرویی طیفی ایجاد نکنند. از طرف دیگر، محدودیت طیف ممکن است اجازهٔ انتخاب رول‌آف بزرگ را ندهد. در یک مدل ایده‌آل بدون خطای زمان‌بندی و با فیلترهای منطبق، برای انرژی بیت ثابت همهٔ رول‌آف‌ها شرط ISI صفر را برقرار می‌کنند؛ تفاوت اصلی در پهنای باند و محدودیت‌های پیاده‌سازی است.

**نتیجه:** مقدار ۰٫۳۵ می‌تواند یک انتخاب میانی مناسب بین بازده طیفی، بازشدگی چشم و پیچیدگی پیاده‌سازی باشد؛ اما بهترین مقدار نهایی باید با توجه به باند در دسترس، دقت هم‌زمانی، طول فیلتر و محدودیت‌های تقویت‌کننده انتخاب شود.

<h2 id="simulation">تکلیف ۳ — شبیه‌سازی آفلاین</h2>
<h3>۳–۱. زنجیرهٔ شبیه‌سازی و تنظیمات اجرا</h3>
<p>نمادهای تصادفی با نگاشت <code>[-1, 1]</code> تولید شده‌اند. شاخهٔ اول با بلوک Repeat پالس مستطیلی می‌سازد؛ شاخهٔ دوم از فیلتر RRC فرستنده عبور می‌کند و شاخهٔ سوم پس از فیلتر RRC گیرنده، پاسخ کلی نزدیک به کسینوس بالارفته (RC) را ایجاد می‌کند. اندازه‌گیر چشم موجود، بازشدگی عمودی، پهنای نسبی چشم و بهترین فاز نمونه‌برداری را گزارش می‌کند. اعداد جدول‌ها مستقیماً از پنل عددی عکس‌ها رونویسی شده‌اند و خوانش یک تصویر هستند، نه میانگین چند اجرا.</p>
<p><strong>نرخ واقعی ثبت‌ها:</strong> در تصاویر طیف، کنترل بالای پنجره مقدار <bdi class="num" dir="ltr">30</bdi> دارد و در کد همراه نیز <code>sps=30</code> و <code>samp_rate=1e6</code> ذخیره شده است. بنابراین نرخ نماد این ثبت‌ها <bdi class="num" dir="ltr">33.333 kBaud</bdi> و دورهٔ نماد <bdi class="num" dir="ltr">30 µs</bdi> است؛ بازهٔ دو نمادی <bdi class="num" dir="ltr">60 µs</bdi> در نمودارهای چشمی نیز همین نتیجه را تأیید می‌کند. برچسب «Filter length (symbols)» این کنترل به متغیر sps متصل است؛ طول واقعی فیلتر با متغیر مستقل span تعیین می‌شود. در نتیجه پیش‌بینی‌های نظری تکلیف ۴ برای <bdi class="num" dir="ltr">100 kBaud</bdi> از خوانش‌های این اجراها جدا آورده شده‌اند.</p>
<div class="table-scroll" tabindex="0"><table><thead><tr><th>پارامتر</th><th>مقدار ثبت‌شده / مبنا</th></tr></thead><tbody>
<tr><td>نرخ نمونه‌برداری</td><td><bdi class="num" dir="ltr">1 MS/s</bdi></td></tr>
<tr><td>تعداد نمونه در هر نماد</td><td><bdi class="num" dir="ltr">30</bdi></td></tr>
<tr><td>نرخ نماد / دورهٔ نماد</td><td><bdi class="num" dir="ltr">33.333 kBaud / 30 µs</bdi></td></tr>
<tr><td>رول‌آف مبنا</td><td><bdi class="num" dir="ltr">0.35</bdi></td></tr>
<tr><td>طول فیلتر مبنا</td><td><bdi class="num" dir="ltr">span = 11؛ Num Taps = 331</bdi></td></tr>
<tr><td>FFT در عکس طیف</td><td><bdi class="num" dir="ltr">4096؛ Blackman–Harris</bdi></td></tr>
<tr><td>طول منبع تک‌پالس در کد همراه</td><td><bdi class="num" dir="ltr">62 نماد: [1.0] + [0.0]*61</bdi></td></tr>
</tbody></table></div>
<p>نام فایل‌های تصاویر، مقادیر جاروب alpha و span را مشخص می‌کند. تنظیم نویز در همهٔ برش‌های چشم دیده نمی‌شود؛ در تصویر زمانی نمادهای تصادفی مقدار صفر و در تصاویر زمانی مقایسهٔ RRC مقدار <bdi class="num" dir="ltr">0.0200</bdi> نمایش داده شده است. بنابراین برای تمام عکس‌ها فرض نویز یکسان اعلام نمی‌شود. در فلوگراف، نویز پس از فیلتر فرستنده اضافه می‌شود و نمودار RRC ارسالی از پیش از محل افزودن نویز گرفته می‌شود.</p>
<h3>۳–۲. پالس تنها در حوزهٔ زمان و فرکانس</h3>
<figure><a href="assets/lab04/prelab/images/part3_pulses_in_time.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_pulses_in_time.png" alt="شکل ۳–۱. پالس مربعی لبه‌های تیز دارد، ولی پالس‌های شکل‌داده‌شده با دنباله‌های میرا در زمان گسترش یافته‌اند؛ نمای &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0–1200 µs&lt;/bdi&gt; عکس، جزئیات نزدیک قله را فشرده نشان می‌دهد."></a><figcaption>شکل ۳–۱. پالس مربعی لبه‌های تیز دارد، ولی پالس‌های شکل‌داده‌شده با دنباله‌های میرا در زمان گسترش یافته‌اند؛ نمای <bdi class="num" dir="ltr">0–1200 µs</bdi> عکس، جزئیات نزدیک قله را فشرده نشان می‌دهد.</figcaption></figure>
<figure><a href="assets/lab04/prelab/images/part3_pulses_spectrum.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_pulses_spectrum.png" alt="شکل ۳–۲. طیف پالس مربعی دارای لوب‌های جانبی گسترده است و شکل‌دهی RRC و RC انرژی خارج از باند اصلی را کاهش می‌دهد؛ تکرار دوره‌ای تک‌پالس باعث ساختار خطی طیف می‌شود."></a><figcaption>شکل ۳–۲. طیف پالس مربعی دارای لوب‌های جانبی گسترده است و شکل‌دهی RRC و RC انرژی خارج از باند اصلی را کاهش می‌دهد؛ تکرار دوره‌ای تک‌پالس باعث ساختار خطی طیف می‌شود.</figcaption></figure>
<p>در کد ذخیره‌شده فقط یک نماد غیرصفر وجود دارد، اما طول بردار <bdi class="num" dir="ltr">62</bdi> است؛ در نتیجه شرط «یک نماد از هر <bdi class="num" dir="ltr">64</bdi> نماد» دقیقاً در این نسخه پیاده نشده است. برای انطباق کامل، بردار باید <code>[1.0] + [0.0]*63</code> باشد. تصاویر اصلی بدون تغییر پیوست شده‌اند.</p>
<h3>۳–۳. نمادهای تصادفی و مقایسهٔ طیف‌ها</h3>
<figure><a href="assets/lab04/prelab/images/part3_random_symbols_cosine.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_random_symbols_cosine.png" alt="شکل ۳–۳. خروجی پس از فیلتر منطبق برای نمادهای تصادفی؛ تغییرات میان نمادها پیوسته است و نمودار چشمی پایین، همگرایی نمونه‌ها به دو سطح تصمیم را نشان می‌دهد."></a><figcaption>شکل ۳–۳. خروجی پس از فیلتر منطبق برای نمادهای تصادفی؛ تغییرات میان نمادها پیوسته است و نمودار چشمی پایین، همگرایی نمونه‌ها به دو سطح تصمیم را نشان می‌دهد.</figcaption></figure>
<p>فاصلهٔ لحظه‌های تصمیم در اجرای ثبت‌شده <bdi class="num" dir="ltr">30 µs</bdi> است. در نمودار چشمی پس از فیلتر، زمان‌های <bdi class="num" dir="ltr">0، 30، 60 µs</bdi> محل همگرایی مسیرها به سطوح نزدیک <bdi class="num" dir="ltr">±1</bdi> هستند. مبدأ نمودار زمانیِ تحریک‌شده الزاماً با فاز تصمیم یکسان نیست؛ بنابراین روی عکس زمانیِ موجود، نقاط تصمیمِ فاقد مرجع فاز علامت‌گذاری نشده‌اند.</p>
<figure><a href="assets/lab04/prelab/images/part3_random_symbols_spectrum.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_random_symbols_spectrum.png" alt="شکل ۳–۴. طیف هم‌زمان سه سیگنال تصادفی با &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.35&lt;/bdi&gt;؛ منحنی آبی مستطیلی است، منحنی قرمز RRC و منحنی سبز خروجی پس از فیلتر منطبق است."></a><figcaption>شکل ۳–۴. طیف هم‌زمان سه سیگنال تصادفی با <bdi class="num" dir="ltr">alpha=0.35</bdi>؛ منحنی آبی مستطیلی است، منحنی قرمز RRC و منحنی سبز خروجی پس از فیلتر منطبق است.</figcaption></figure>
<p>در طیف ثبت‌شده، صفرهای متوالی پالس مربعی تقریباً با فاصلهٔ <bdi class="num" dir="ltr">33.3 kHz</bdi> دیده می‌شوند و با نرخ نماد استنباط‌شده سازگارند. مرز نظری RRC و RC در این اجرا برای رول‌آف <bdi class="num" dir="ltr">0.35</bdi> برابر <bdi class="num" dir="ltr">±22.5 kHz</bdi> است؛ در فیلتر محدود، خارج این محدوده الزاماً صفر دقیق نداریم. محور عمودی «Relative Gain (dB)» است و از این عکس توان مطلق یا پهنای <bdi class="num" dir="ltr">99%</bdi> استخراج نشده است.</p>
<h3>۳–۴. اثر رول‌آف بر نمودار چشمی</h3>
<div class="table-scroll" tabindex="0"><table><thead><tr><th>alpha</th><th>span</th><th>بازشدگی چشم</th><th>پهنای چشم / T</th><th>بهترین فاز (نمونه)</th></tr></thead><tbody>
<tr><td><bdi class="num" dir="ltr">0.2</bdi></td><td><bdi class="num" dir="ltr">11</bdi></td><td><bdi class="num" dir="ltr">0.981675</bdi></td><td><bdi class="num" dir="ltr">0.533333</bdi></td><td><bdi class="num" dir="ltr">0</bdi></td></tr>
<tr><td><bdi class="num" dir="ltr">0.35</bdi></td><td><bdi class="num" dir="ltr">11</bdi></td><td><bdi class="num" dir="ltr">0.990975</bdi></td><td><bdi class="num" dir="ltr">0.633333</bdi></td><td><bdi class="num" dir="ltr">0</bdi></td></tr>
<tr><td><bdi class="num" dir="ltr">0.5</bdi></td><td><bdi class="num" dir="ltr">11</bdi></td><td><bdi class="num" dir="ltr">0.993667</bdi></td><td><bdi class="num" dir="ltr">0.766667</bdi></td><td><bdi class="num" dir="ltr">0</bdi></td></tr>
<tr><td><bdi class="num" dir="ltr">1</bdi></td><td><bdi class="num" dir="ltr">11</bdi></td><td><bdi class="num" dir="ltr">0.997734</bdi></td><td><bdi class="num" dir="ltr">0.966667</bdi></td><td><bdi class="num" dir="ltr">0</bdi></td></tr>
</tbody></table></div>
<p>با افزایش رول‌آف از <bdi class="num" dir="ltr">0.2</bdi> به <bdi class="num" dir="ltr">1</bdi>، بازشدگی عمودی ثبت‌شده از <bdi class="num" dir="ltr">0.981675</bdi> به <bdi class="num" dir="ltr">0.997734</bdi> و پهنای نسبی چشم از <bdi class="num" dir="ltr">0.533333</bdi> به <bdi class="num" dir="ltr">0.966667</bdi> افزایش یافته است. در این جاروب، چشم پس از فیلتر در هر چهار حالت نزدیک به باز کامل است و تفاوت برجسته‌تر در تحمل خطای زمان‌بندی دیده می‌شود. بهترین فاز در هر چهار تصویر صفر گزارش شده است.</p>
<figure><a href="assets/lab04/prelab/images/part3_eye_diagrams_alpha0.2.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_eye_diagrams_alpha0.2.png" alt="شکل ۳–5. چشم پیش از فیلتر در بالا و پس از فیلتر در پایین، برای &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.2&lt;/bdi&gt;؛ خوانش بازشدگی پس از فیلتر &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.981675&lt;/bdi&gt; است."></a><figcaption>شکل ۳–5. چشم پیش از فیلتر در بالا و پس از فیلتر در پایین، برای <bdi class="num" dir="ltr">alpha=0.2</bdi>؛ خوانش بازشدگی پس از فیلتر <bdi class="num" dir="ltr">0.981675</bdi> است.</figcaption></figure>
<figure><a href="assets/lab04/prelab/images/part3_eye_diagrams_alpha0.35.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_eye_diagrams_alpha0.35.png" alt="شکل ۳–6. چشم پیش از فیلتر در بالا و پس از فیلتر در پایین، برای &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.35&lt;/bdi&gt;؛ خوانش بازشدگی پس از فیلتر &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.990975&lt;/bdi&gt; است."></a><figcaption>شکل ۳–6. چشم پیش از فیلتر در بالا و پس از فیلتر در پایین، برای <bdi class="num" dir="ltr">alpha=0.35</bdi>؛ خوانش بازشدگی پس از فیلتر <bdi class="num" dir="ltr">0.990975</bdi> است.</figcaption></figure>
<figure><a href="assets/lab04/prelab/images/part3_eye_diagrams_alpha0.5.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_eye_diagrams_alpha0.5.png" alt="شکل ۳–7. چشم پیش از فیلتر در بالا و پس از فیلتر در پایین، برای &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.5&lt;/bdi&gt;؛ خوانش بازشدگی پس از فیلتر &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.993667&lt;/bdi&gt; است."></a><figcaption>شکل ۳–7. چشم پیش از فیلتر در بالا و پس از فیلتر در پایین، برای <bdi class="num" dir="ltr">alpha=0.5</bdi>؛ خوانش بازشدگی پس از فیلتر <bdi class="num" dir="ltr">0.993667</bdi> است.</figcaption></figure>
<figure><a href="assets/lab04/prelab/images/part3_eye_diagrams_alpha1.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_eye_diagrams_alpha1.png" alt="شکل ۳–8. چشم پیش از فیلتر در بالا و پس از فیلتر در پایین، برای &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=1&lt;/bdi&gt;؛ خوانش بازشدگی پس از فیلتر &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.997734&lt;/bdi&gt; است."></a><figcaption>شکل ۳–8. چشم پیش از فیلتر در بالا و پس از فیلتر در پایین، برای <bdi class="num" dir="ltr">alpha=1</bdi>؛ خوانش بازشدگی پس از فیلتر <bdi class="num" dir="ltr">0.997734</bdi> است.</figcaption></figure>
<h3>۳–۵. اثر طول محدود فیلتر</h3>
<div class="table-scroll" tabindex="0"><table><thead><tr><th>span</th><th>alpha</th><th>بازشدگی چشم</th><th>پهنای چشم / T</th><th>تعداد ضرایب هر فیلتر</th></tr></thead><tbody>
<tr><td><bdi class="num" dir="ltr">2</bdi></td><td><bdi class="num" dir="ltr">0.35</bdi></td><td><bdi class="num" dir="ltr">0.621694</bdi></td><td><bdi class="num" dir="ltr">0.966667</bdi></td><td><bdi class="num" dir="ltr">61</bdi></td></tr>
<tr><td><bdi class="num" dir="ltr">4</bdi></td><td><bdi class="num" dir="ltr">0.35</bdi></td><td><bdi class="num" dir="ltr">0.861246</bdi></td><td><bdi class="num" dir="ltr">0.833333</bdi></td><td><bdi class="num" dir="ltr">121</bdi></td></tr>
<tr><td><bdi class="num" dir="ltr">8</bdi></td><td><bdi class="num" dir="ltr">0.35</bdi></td><td><bdi class="num" dir="ltr">0.966399</bdi></td><td><bdi class="num" dir="ltr">0.633333</bdi></td><td><bdi class="num" dir="ltr">241</bdi></td></tr>
<tr><td><bdi class="num" dir="ltr">12</bdi></td><td><bdi class="num" dir="ltr">0.35</bdi></td><td><bdi class="num" dir="ltr">0.996623</bdi></td><td><bdi class="num" dir="ltr">0.633333</bdi></td><td><bdi class="num" dir="ltr">361</bdi></td></tr>
</tbody></table></div>
<p>افزایش span از <bdi class="num" dir="ltr">2</bdi> به <bdi class="num" dir="ltr">12</bdi>، بازشدگی عمودی را از <bdi class="num" dir="ltr">0.621694</bdi> به <bdi class="num" dir="ltr">0.996623</bdi> رسانده است. فیلتر کوتاه دنباله‌های بیشتری را قطع می‌کند و ISI باقی‌مانده افزایش می‌یابد. پهنای گزارش‌شده در span کوتاه بزرگ‌تر است، اما کد اندازه‌گیر آن را صرفاً کسر فازهای دارای بازشدگی بیشتر از <bdi class="num" dir="ltr">0.05</bdi> می‌شمارد؛ این کمیت لزوماً عرض یک ناحیهٔ پیوسته با حاشیهٔ نویز مناسب نیست و نباید بزرگ‌بودن آن را به‌تنهایی برتری فیلتر کوتاه دانست.</p>
<figure><a href="assets/lab04/prelab/images/part3_span2.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_span2.png" alt="شکل ۳–9. اثر کوتاه‌سازی فیلتر با &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;span=2&lt;/bdi&gt; و &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.35&lt;/bdi&gt;؛ بازشدگی عمودی &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.621694&lt;/bdi&gt; ثبت شده است."></a><figcaption>شکل ۳–9. اثر کوتاه‌سازی فیلتر با <bdi class="num" dir="ltr">span=2</bdi> و <bdi class="num" dir="ltr">alpha=0.35</bdi>؛ بازشدگی عمودی <bdi class="num" dir="ltr">0.621694</bdi> ثبت شده است.</figcaption></figure>
<figure><a href="assets/lab04/prelab/images/part3_span4.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_span4.png" alt="شکل ۳–10. اثر کوتاه‌سازی فیلتر با &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;span=4&lt;/bdi&gt; و &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.35&lt;/bdi&gt;؛ بازشدگی عمودی &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.861246&lt;/bdi&gt; ثبت شده است."></a><figcaption>شکل ۳–10. اثر کوتاه‌سازی فیلتر با <bdi class="num" dir="ltr">span=4</bdi> و <bdi class="num" dir="ltr">alpha=0.35</bdi>؛ بازشدگی عمودی <bdi class="num" dir="ltr">0.861246</bdi> ثبت شده است.</figcaption></figure>
<figure><a href="assets/lab04/prelab/images/part3_span8.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_span8.png" alt="شکل ۳–11. اثر کوتاه‌سازی فیلتر با &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;span=8&lt;/bdi&gt; و &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.35&lt;/bdi&gt;؛ بازشدگی عمودی &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.966399&lt;/bdi&gt; ثبت شده است."></a><figcaption>شکل ۳–11. اثر کوتاه‌سازی فیلتر با <bdi class="num" dir="ltr">span=8</bdi> و <bdi class="num" dir="ltr">alpha=0.35</bdi>؛ بازشدگی عمودی <bdi class="num" dir="ltr">0.966399</bdi> ثبت شده است.</figcaption></figure>
<figure><a href="assets/lab04/prelab/images/part3_span12.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_span12.png" alt="شکل ۳–12. اثر کوتاه‌سازی فیلتر با &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;span=12&lt;/bdi&gt; و &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.35&lt;/bdi&gt;؛ بازشدگی عمودی &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.996623&lt;/bdi&gt; ثبت شده است."></a><figcaption>شکل ۳–12. اثر کوتاه‌سازی فیلتر با <bdi class="num" dir="ltr">span=12</bdi> و <bdi class="num" dir="ltr">alpha=0.35</bdi>؛ بازشدگی عمودی <bdi class="num" dir="ltr">0.996623</bdi> ثبت شده است.</figcaption></figure>
<h3>۳–۶. مقایسهٔ قله‌ها برای دو رول‌آف</h3>
<figure><a href="assets/lab04/prelab/images/part3_RRC_alpha0.2.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_RRC_alpha0.2.png" alt="شکل ۳–۱۳. خروجی زمانی RRC برای &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.2&lt;/bdi&gt;؛ بعضی قله‌ها از محدودهٔ عمودی نمایش عبور کرده‌اند، پس قلهٔ دقیق از این عکس قابل خواندن نیست."></a><figcaption>شکل ۳–۱۳. خروجی زمانی RRC برای <bdi class="num" dir="ltr">alpha=0.2</bdi>؛ بعضی قله‌ها از محدودهٔ عمودی نمایش عبور کرده‌اند، پس قلهٔ دقیق از این عکس قابل خواندن نیست.</figcaption></figure>
<figure><a href="assets/lab04/prelab/images/part3_RRC_alpha0.5.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part3_RRC_alpha0.5.png" alt="شکل ۳–۱۴. خروجی زمانی RRC برای &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.5&lt;/bdi&gt; در مقیاس مشابه، قله‌های مهارشده‌تری نسبت به عکس رول‌آف کوچک‌تر نشان می‌دهد."></a><figcaption>شکل ۳–۱۴. خروجی زمانی RRC برای <bdi class="num" dir="ltr">alpha=0.5</bdi> در مقیاس مشابه، قله‌های مهارشده‌تری نسبت به عکس رول‌آف کوچک‌تر نشان می‌دهد.</figcaption></figure>
<p>مقایسهٔ کیفی با جمع‌شدن دنباله‌های طولانی‌تر در رول‌آف کوچک سازگار است. چون همهٔ قله‌های عکس اول در کادر نیستند و میانگین توان ثبت نشده است، مقدار عددی PAPR از این دو تصویر گزارش نمی‌شود.</p>
<h2 id="prediction">تکلیف ۴ — جدول پیش‌بینی و مقایسه با ثبت‌های شبیه‌سازی</h2>
<h3>۴–۱. خوانش مستقیم با و بدون فیلتر گیرنده</h3>
<div class="table-scroll" tabindex="0"><table><thead><tr><th>محل اندازه‌گیری</th><th>بازشدگی چشم</th><th>پهنای چشم / T</th><th>بهترین فاز (نمونه)</th></tr></thead><tbody>
<tr><td>پس از فیلتر گیرنده</td><td><bdi class="num" dir="ltr">0.991245</bdi></td><td><bdi class="num" dir="ltr">0.633333</bdi></td><td><bdi class="num" dir="ltr">0</bdi></td></tr>
<tr><td>پیش از فیلتر گیرنده؛ اتصال اندازه‌گیر به خروجی Add</td><td><bdi class="num" dir="ltr">0.682939</bdi></td><td><bdi class="num" dir="ltr">0.766667</bdi></td><td><bdi class="num" dir="ltr">17</bdi></td></tr>
</tbody></table></div>
<figure><a href="assets/lab04/prelab/images/part4_eye_opening1.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part4_eye_opening1.png" alt="شکل ۴–۱. خوانش پس از فیلتر گیرنده با &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;alpha=0.35&lt;/bdi&gt; و &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;span=11&lt;/bdi&gt;؛ بازشدگی &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.991245&lt;/bdi&gt; است."></a><figcaption>شکل ۴–۱. خوانش پس از فیلتر گیرنده با <bdi class="num" dir="ltr">alpha=0.35</bdi> و <bdi class="num" dir="ltr">span=11</bdi>؛ بازشدگی <bdi class="num" dir="ltr">0.991245</bdi> است.</figcaption></figure>
<figure><a href="assets/lab04/prelab/images/part4_eye_opening2_add_block_directly_connected_to_eye.png" target="_blank" rel="noopener"><img loading="lazy" src="assets/lab04/prelab/images/part4_eye_opening2_add_block_directly_connected_to_eye.png" alt="شکل ۴–۲. خوانش پیش از فیلتر گیرنده بر اساس نام فایلِ ثبت اتصال مستقیم Add به اندازه‌گیر؛ بازشدگی &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;0.682939&lt;/bdi&gt; و بهترین فاز &lt;bdi class=&quot;num&quot; dir=&quot;ltr&quot;&gt;17&lt;/bdi&gt; نمونه است."></a><figcaption>شکل ۴–۲. خوانش پیش از فیلتر گیرنده بر اساس نام فایلِ ثبت اتصال مستقیم Add به اندازه‌گیر؛ بازشدگی <bdi class="num" dir="ltr">0.682939</bdi> و بهترین فاز <bdi class="num" dir="ltr">17</bdi> نمونه است.</figcaption></figure>
<p>فیلتر منطبق بازشدگی را به اندازهٔ <bdi class="num" dir="ltr">0.308306</bdi> واحد نرمال‌شده افزایش داده است. خوانش مستقل جاروب رول‌آف برای همان alpha و span برابر <bdi class="num" dir="ltr">0.990975</bdi> است؛ اختلاف کوچک با <bdi class="num" dir="ltr">0.991245</bdi> حاصل تفاوت پنجرهٔ داده در دو تصویر است و دو خوانش به‌جای هم جایگزین نشده‌اند. فاز <bdi class="num" dir="ltr">17</bdi> در تصویر دوم با sps برابر <bdi class="num" dir="ltr">30</bdi> سازگار است و نباید به‌عنوان فاز یک اجرای <bdi class="num" dir="ltr">sps=10</bdi> گزارش شود.</p>
<h3>۴–۲. جدول خواسته‌شده در دستور کار</h3>
<div class="table-scroll" tabindex="0"><table><thead><tr><th>ردیف و کمیت</th><th>پیش‌بینی در مبنای خواسته‌شدهٔ 100 kBaud</th><th>نتیجهٔ ثبت‌های موجود / دادهٔ مورد نیاز</th></tr></thead><tbody>
<tr><td>۱. پهنای کامل نظری برای alphaهای 0.2، 0.35 و 0.5</td><td><bdi class="num" dir="ltr">120، 135، 150 kHz</bdi></td><td>در نرخ واقعی <bdi class="num" dir="ltr">33.333 kBaud</bdi>، مقادیر نظری متناظر <bdi class="num" dir="ltr">40، 45، 50 kHz</bdi> هستند؛ اندازه‌گیری مستقل لبه‌ها در عکس‌ها ثبت نشده است.</td></tr>
<tr><td>۲. بازشدگی پس از فیلتر؛ alpha=0.35، span=11</td><td>در حالت ایده‌آل نزدیک <bdi class="num" dir="ltr">1</bdi>؛ فیلتر محدود کمتر از ایده‌آل</td><td><bdi class="num" dir="ltr">0.991245</bdi>؛ خوانش شبیه‌سازی با sps=<bdi class="num" dir="ltr">30</bdi></td></tr>
<tr><td>۳. بازشدگی بدون فیلتر گیرنده</td><td>کاهش بازشدگی به‌علت نبود پاسخ کلی RC</td><td><bdi class="num" dir="ltr">0.682939</bdi></td></tr>
<tr><td>۴. بازشدگی با span=2 و span=4</td><td>انتظار بهبود با افزایش طول</td><td><bdi class="num" dir="ltr">0.621694 و 0.861246</bdi> به‌ترتیب؛ خوانش در نرخ ثبت‌شده</td></tr>
<tr><td>۵. کدام رول‌آف قلهٔ بلندتری می‌سازد؟</td><td>انتظار قله‌های بزرگ‌تر برای <bdi class="num" dir="ltr">alpha=0.2</bdi> به‌علت هم‌پوشانی دنباله‌ها</td><td>عکس‌ها این مقایسه را به‌صورت کیفی پشتیبانی می‌کنند؛ مقدار دقیق قله/PAPR موجود نیست.</td></tr>
<tr><td>۶. تأخیر کل دو فیلتر؛ span=11</td><td><bdi class="num" dir="ltr">11 × 10 µs = 110 µs</bdi>؛ تعداد ضرایب هر فیلتر <bdi class="num" dir="ltr">111</bdi></td><td>برای تنظیمات ثبت‌شده: <bdi class="num" dir="ltr">11 × 30 µs = 330 µs</bdi>؛ هر فیلتر <bdi class="num" dir="ltr">331</bdi> ضریب و تأخیر اسمی <bdi class="num" dir="ltr">165 µs</bdi> دارد. این عدد محاسباتی است و از منحنی‌های هم‌تراز اندازه‌گیری نشده است.</td></tr>
<tr><td>۷. توان ورودی گیرنده با تنظیمات آغازین</td><td>نیازمند توان مرجع فرستنده، دامنهٔ دیجیتال، تضعیف و تلفات اتصال</td><td>تنظیمات سخت‌افزاری در مجموعهٔ ارسالی موجود نیست؛ این شبیه‌سازی به‌تنهایی توان dBm تعیین نمی‌کند.</td></tr>
<tr><td>۸. رول‌آف تیم و کمترین span برای بازشدگی 0.9</td><td>پهنای کامل: <bdi class="num" dir="ltr">(1 + alpha_team) × 100 kHz</bdi></td><td>رول‌آف تیم اعلام نشده است. برای alpha=<bdi class="num" dir="ltr">0.35</bdi>، کوچک‌ترین طولِ آزمایش‌شدهٔ دارای بازشدگی بیشتر از <bdi class="num" dir="ltr">0.9</bdi>، span=<bdi class="num" dir="ltr">8</bdi> است؛ چون طول‌های میانی بررسی نشده‌اند، کمینهٔ قطعی نیست.</td></tr>
</tbody></table></div>
<p>ستون سوم خوانش‌ها و نتایج شبیه‌سازی ارسالی را نشان می‌دهد؛ اندازه‌گیری سخت‌افزاری انجام‌شده تلقی نمی‌شود. برای تکمیل انطباق تکلیف با نرخ <bdi class="num" dir="ltr">100 kBaud</bdi>، اجراهای متناظر باید با sps=<bdi class="num" dir="ltr">10</bdi> تکرار شوند. همچنین برای نسخهٔ نهایی، یک نمای نزدیک زمانی با نقاط تصمیم علامت‌خورده، منبع تک‌پالس <bdi class="num" dir="ltr">64</bdi> نمادی، تنظیمات توان اتصال و رول‌آف اختصاصی تیم لازم است.</p>
<h3>۴–۳. فایل‌های قابل دریافت</h3>
<ul class="downloads">
<li><a href="assets/lab04/prelab/eye_readings.csv" download>جدول خوانش‌های استخراج‌شده (CSV)</a></li>
<li><a href="assets/lab04/prelab/eye_readings.json" download>خوانش‌ها و مشخصات نرخ (JSON)</a></li>
<li><a href="assets/lab04/prelab/code/lab04_sim.grc" download>فلوگراف ذخیره‌شدهٔ ارسالی</a></li>
<li><a href="assets/lab04/prelab/code/lab05_sim.py" download>کد تولیدشدهٔ شبیه‌سازی ارسالی</a></li>
<li><a href="assets/lab04/prelab/code/lab05_sim_eye_meter.py" download>کد اندازه‌گیر چشم</a></li>
</ul>
<p>اعداد اعشاری با همان دقت نمایشگر حفظ شده‌اند؛ این تعداد رقم، دقت یا عدم‌قطعیت آماری اندازه‌گیری را تضمین نمی‌کند. با کلیک روی هر تصویر می‌توان نسخهٔ اصلی را در اندازهٔ کامل دید.</p>

## منابع

1. آزمایشگاه رادیو نرم‌افزار، دانشکدهٔ مهندسی برق، دانشگاه صنعتی شریف، «مبانی نظری: شکل‌دهی پالس و فیلتر منطبق»، آزمایش ۴، روابط (۱) تا (۸)، صفحات ۱ تا ۵؛ فایل `theory_04_pulse_shaping.pdf`.
2. آزمایشگاه رادیو نرم‌افزار، «راهنمای پیش‌ازجلسهٔ آزمایش ۴: شکل‌دهی پالس و فیلتر منطبق»، صفحهٔ ۲؛ فایل `prelab_04_pulse_shaping.pdf`.
3. J. G. Proakis and M. Salehi, *Digital Communications*, 5th ed., McGraw-Hill, 2008, sections 4.2 and 9.2.
4. M. Lichtman, *PySDR: A Guide to SDR and DSP using Python*, [Pulse Shaping](https://pysdr.org/content/pulse_shaping.html).
