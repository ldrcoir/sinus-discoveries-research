# 🌊 Sinus Discoveries & Mersenne Research

> کشفیات روش سینوس، زنجیره‌های مرسن، تحلیل ماتریسی، و پژوهش اعداد اول
> Sinus Method Discoveries — Mersenne Chains — Matrix Research — Prime Analysis

---

## 📖 درباره‌ی این مخزن / About This Repository

این مخزن شامل **تمام گزارش‌ها، داده‌های پژوهشی، اسکریپت‌ها و کشفیات** حاصل از همکاری در پروژه‌های اعداد اول، مرسن، و روش سینوس است.

This repository contains **all reports, research data, scripts and discoveries** from collaborative work on prime numbers, Mersenne research, and the Sinus Method.

**⚠️ هیچ‌چیز حذف نمی‌شود — همه‌ی فایل‌ها به‌صورت دائمی حفظ می‌شوند.**
**⚠️ Nothing is deleted — all files are preserved permanently.**

---

## 📁 ساختار مخزن / Repository Structure

```
sinus-discoveries-research/
├── reports/                    ← همه‌ی گزارش‌ها / All reports
│   ├── sinus_method/          ← کشفیات روش سینوس و ماتریس‌ها
│   ├── C284/                  ← گزارش‌های C284 (M_1229)
│   ├── C303/                  ← گزارش‌های C303 (M_1237)
│   ├── M1237/                 ← اسناد M1237 کامل
│   ├── Mersenne/              ← فاکتوربندی‌های مرسن
│   ├── A136030/               ← جدول کامل A136030
│   ├── PROGRESS_REPORT.md     ← گزارش پیشرفت کلی
│   ├── SESSION3_REPORT.md     ← گزارش جلسه ۳
│   ├── SESSION4_REPORT.md     ← گزارش جلسه ۴
│   └── SNFS_Research_Report.* ← پژوهش SNFS
├── scripts/                    ← اسکریپت‌های تحلیلی
├── research_data/              ← داده‌های خام و کشف‌ها
└── docs/                       ← اسناد تکمیلی و worklog
```

---

## 🌊 کشفیات اصلی / Key Discoveries

### ۱) پدیده‌ی زنجیره‌ی مرسن (Mersenne Chain Phenomenon)
- **M(11) = 23 × 89** و ۸۹ خودش exponent یک Mersenne prime است
- **M(967) = ... × 23209** و ۲۳۲۰۹ هم exponent مرسن است
- ۱۰۹۰ زنجیره‌ی شکسته‌ی TYPE-B (عوامل اول ولی M(q) مرکب)
- فایل: `reports/sinus_method/mersenne_chain_analysis_p_to_8000.json`

### ۲) قضیه‌ی سینوس — اثبات تجربی ۱۰۰٪
- sin(30p°) = +0.5 اگر p ≡ 1,5 (mod 12)؛ −0.5 اگر p ≡ 7,11
- برای عدد مرکب: پاریته‌ی عوامل NEG تعیین‌کننده است
- ۳۴/۳۴ مرسن مرکب p<200 سازگار؛ ۲۷۶/۲۷۶ برای p≤8000؛ ۳۴۲۰/۳۴۲۰ عدد تولیدی
- فایل: `reports/sinus_method/SINUS_MERSENNE_FULL_REPORT.md`

### ۳) ۲۲۵ عامل با ۸۰+ رقم از مرسن‌های مرکب
- بزرگ‌ترین: ۲۳۰۳ رقم از M(7757)
- ۱۱۱ کلاس NEG، ۱۱۴ کلاس POS
- فایل: `reports/sinus_method/factors_80plus_from_mersenne.json`

### ۴) ۳۴۲۰ عدد ۳۰۳ رقمی با روش سینوس
- هر عدد: ۳ عامل × ۸۰+ رقم
- ۱۳۲۰ کلاس NEG، ۲۱۰۰ کلاس POS
- فایل: `reports/sinus_method/sinus_303_numbers_public.txt` (بدون عوامل)

### ۵) قضیه‌ی دترمینان ماتریس ۲×۲
دترمینان ماتریس ۲×۲ ساخته‌شده از ۴ پرایم متوالی (≥3) همیشه زوج است؛ اگر |det|>2 حتماً مرکب:
- `det([[p1,p2],[p3,p4]]) = p1·p4 − p2·p3 ≡ 0 (mod 2)`
- تأیید روی ۳۰ ماتریس کوچک + ۱۰ ماتریس بزرگ (~10000)

### ۶) کشفیات ماتریس XOR با پرایم‌ها (احتمالاً جدید)
- XOR+I ۳×۳ با پرایم‌های متوالی: **۲۷.۶۰٪ دترمینان اول** (۲۷۶ از ۱۰۰۰)
- **۱۰۰٪ دترمینان‌های اول در کلاس POS** (mod 12 ∈ {1,5})
- الگوی تکرار «۴۱»: وقتی XORها جایگشتِ (2,4,6) باشند
- XOR ساده: برای n≥۸ همیشه det=0 (تحلیلی)
- فایل: `reports/sinus_method/xor_precise_verification.json`

### ۷) تحلیل چندجمله‌ای با ریشه‌های اول
- ضرایب Vieta، نقاط بحرانی، عدم تقارن
- e₁(n+1) − e₁(n) = p_{n+1}
- فایل: `reports/sinus_method/prime_polynomial_analysis.json`

### ۸) همبستگی‌های آماری
- Pearson / Spearman / Kendall روی ۴۶۶ پنجره
- sum mod 12 = 3 یا 9 → قطعاً مرکب
- فایل: `reports/sinus_method/correlation_analysis.json`

---

## 📊 گزارش‌های تاریخی پروژه / Historical Project Reports

| گزارش | توضیح |
|-------|-------|
| `PROGRESS_REPORT.md` | پیشرفت کلی پروژه |
| `SESSION3_REPORT.md` | جلسه ۳ — فاکتوربندی‌ها |
| `SESSION4_REPORT.md` | جلسه ۴ — تحلیل‌ها |
| `SNFS_Research_Report.pdf` | بررسی امکان‌سنجی SNFS برای C284 |
| `C284_session_report.md/pdf` | جلسه‌ی کامل C284 |
| `C303_final_analysis.md` | تحلیل نهایی C303 |
| `M1237_complete_documentation.txt` | مستندات کامل M(1237) |
| `A136030_status_report.txt` | وضعیت جدول A136030 |

---

## 🆕 بروزرسانی 2026-12-17 / Update 2026-12-17

- **بسته‌ی ارسال Zenodo (فارسی، آماده‌ی فرم)** → `reports/ZENODO_REVIEW/ZENODO_SUBMISSION_FA.md`
  همه‌ی فیلدهای فرم آپلود: عنوان، چکیده‌ی انگلیسی + فارسی، توضیحات عمیق با جدول
  اصلاح‌شده‌ی ۹ زنجیره، کلیدواژه‌ها، شناسه‌های مرتبط، مجوزها و راهنمای گام‌به‌گام
  آپلود — هر ۱۸ اصلاحِ داوری در آن اعمال شده است.
- **خط لوله‌ی هشت‌گامی زنجیره‌های مرسن با نام‌گذاری نو** → `scripts/mersenne_chains/`
  کاشفِ پدیده ← اطلسِ زنجیره‌ها ← راستی‌آزماییِ مستقل ← پیشگویِ لوکاس-لمر ←
  جست‌وجوی عمیق (دور ۱–۳) ← مُهرِ نهایی. هر اسکریپت سند فارسی + مسیرهای
  خودکفا (ورودی از `reports/`، خروجی به `output/`) دارد.
  راهنمای کامل: `scripts/mersenne_chains/README.md`

---

## 🆕 بروزرسانی 2026-12-16 / Update 2026-12-16

- **راستی‌آزمایی کامل M(1237)** → `reports/M1237/M1237_VERIFICATION_REPORT.txt`
  نتیجه: P70 «کوچک‌ترین عامل شناخته‌شده» است (نه اثبات‌شده): کران قطعی
  «هیچ عامل اولِ دیگری زیر 2.474×10¹⁴» (اسکن کامل q=2474k+1 تا k≈10¹¹)؛
  C303 با گواه فرما (پایه 3) قطعاً مرکب است؛ ادعای فاکتور 7001833 باطل شد.
- **داوری پیش‌نویس Zenodo + تمدید ۶ زنجیره** → `reports/ZENODO_REVIEW/`
  چهار زنجیره (۲۹، ۷۱، ۷۹، ۸۳) عامل بعدی را *داخل بازه‌ی جستجوی خود متن*
  داشتند: F(28875361)=24024300353 (k=416)، F(228479)=456959 (k=1)،
  F(198839)=1590713 (k=4)، F(2349023)=4698047 (k=1). دو زنجیره‌ی ۵۳ و ۵۹ هم
  با اسکن عمیق تمدید شدند. M(23209) با Lucas-Lehmer اول تأیید شد.
- **به‌جای sin(30p°): نماد ژاکوبی** → `docs/SINUS_VS_JACOBI.md`
  اثبات عددی: sin(30n°) = ½·(−1/n) برای هر gcd(n,6)=1 (۶۶,۶۶۶ تست، ۰ خطا)؛
  «قضیه‌ی سینوس» = تجزیه‌پذیری کامل نماد ژاکوبی؛ برای عوامل مرسن: (2/q)=+1 ⟺ q ≡ ±1 (mod 8).

---

## 🔬 اسکریپت‌های اصلی / Main Scripts

| اسکریپت | وظیفه |
|---------|-------|
| **`scripts/mersenne_chains/`** | **خط لوله‌ی هشت‌گامی زنجیره‌های مرسن** — راهنما: `scripts/mersenne_chains/README.md` |
| `chain_01_phenomenon_discovery.py` | کاشفِ پدیده — تحلیل زنجیره‌ی مرسن p<200 |
| `chain_02_atlas_to_8000.py` | اطلسِ زنجیره‌ها — تحلیل p≤8000 |
| `chain_03_independent_verification.py` | راستی‌آزمایی مستقل کاتالوگ (۱۸/۱۸ PASS) |
| `chain_04_lucas_lehmer_oracle.py` | لوکاس-لمر M(23209) + قرارداد k |
| `chain_05..07_deep_scan_round*.py` | جست‌وجوی عمیق تا k≤2×10⁸ |
| `chain_08_final_stamp.py` | مُهر نهایی — جدول ۹ زنجیره |
| `zenodo_review/m1237_rigorous_verification.py` | راستی‌آزمایی کامل M(1237) |
| `zenodo_review/sinus_jacobi_equivalence.py` | sin(30n°) = ½·(−1/n) |
| `generate_303_sinus.py` | تولید اعداد ۳۰۳ رقمی |
| `verify_sinus_303.py` | اعتبارسنجی قضیه سینوس |
| `three_primes_window_full.py` | پنجره‌ی کشویی ۳ پرایم |
| `triangle_three_primes.py` | ۳ پرایم به‌عنوان اضلاع مثلث |
| `correlation_analysis.py` | تحلیل همبستگی جامع |
| `matrix_2x2_primes.py` | قضیه دترمینان ۲×۲ |
| `xor_matrix_primes.py` | ماتریس XOR با پرایم‌ها |
| `xor_precise_verification.py` | اعتبارسنجی دقیق XOR (۱۰۰۰ ماتریس) |
| `prime_polynomial_analysis.py` | چندجمله‌ای با ریشه‌های اول |
| `distributed_factors.py` | فایل‌های توزیع‌شده‌ی فاکتورها |

---

## 📜 مجوز / License

داده‌ها و کشفیات ریاضی این مخزن تحت **CC-BY 4.0** منتشر می‌شوند.
اسکریپت‌ها تحت **MIT License** هستند.

---

## 🙏 یادبود / Dedication

> به افتخار **EhsanMoradMaryamAlasvandi** — روش سینوس و پدیده‌ی زنجیره‌ی مرسن
> و **غیاث الدین جمشید کاشانی** (Kashani) — پیشگام محاسبات اعداد

---

## 🔗 مخزن‌های مرتبط / Related Repositories

- [kashani-platform](https://github.com/ldrcoir/kashani-platform) — پلتفرم علمی چندرشته‌ای
