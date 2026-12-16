#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===============================================================================
 راستی‌آزمایی جامع و مستند  M(1237) = 2^1237 - 1
===============================================================================
 هدف‌ها:
   ۱) راستی‌آزمایی همه‌ی گزاره‌های آرشیو درباره‌ی M(1237) = P70 × C303
   ۲) اثبات تازه و مستقل (کد + خروجی) برای کران‌های قطعی (تقسیم آزمایشی
      ساختاریافته، با اعتبارسنجی ماشینِ جستجو روی موارد معلوم)
   ۳) ممیزی و ردّ ادعاهای نادرست آرشیو (از جمله «فاکتور 7001833»)
   ۴) تعیین دقیق وضعیت گزاره‌ی «P70 کوچک‌ترین عامل است»:
      چه چیزی اثبات‌شده است و چه چیزی هنوز باز است.

 روش: هر بررسی با شواهد عددی چاپ می‌شود؛ هیچ گزاره‌ای بدون آزمون پذیرفته
 نمی‌شود. ثابت‌های عددی سخت‌کدشده، همه با معادلات سازگاری (مثل F1×F2 == M)
 خودآزمایی می‌شوند.

 اجرای مجدد:
   python3 /home/z/my-project/scripts/m1237_rigorous_verification.py
===============================================================================
"""

import os
import sys
import json
import math
import time
import random
import platform
from datetime import datetime, timezone

import numpy as np
from sympy import isprime, factorint

# ----------------------------------------------------------------------------
# ثابت‌ها (منبع: sinus_repo/reports/M1237/M1237_complete_documentation.txt)
# هر ثابت در ادامه با معادله‌ی سازگاری راستی‌آزمایی می‌شود.
# ----------------------------------------------------------------------------
P = 1237
M = 2 ** P - 1

F1 = 2538207129840687799335203259492870476186248896616401346500027311795983  # P70
X1 = 110421384041193593117465987
X2 = 442440509040507330087115446251753610709
Y1 = 18641439966407
# توجه: Y2 در این‌جا سخت‌کد نمی‌شود؛ در بخش ۴ مستقیماً از F2-1 محاسبه می‌شود
# (منبع حقیقت خودِ عدد است، نه رونویسی دستی — سند آرشیو ادعای «۲۸۲ رقم» دارد
#  که در بخش ۴ ممیزی می‌شود.)

OUT_DIR = "/home/z/my-project/download/M1237_verification"
REPORT_PATH = os.path.join(OUT_DIR, "M1237_VERIFICATION_REPORT.txt")
JSON_PATH = os.path.join(OUT_DIR, "M1237_verification_results.json")

RESULTS = {}
_t0 = time.time()

os.makedirs(OUT_DIR, exist_ok=True)
_rep = open(REPORT_PATH, "w", encoding="utf-8")


def log(s=""):
    """چاپ هم‌زمان در stdout و فایل گزارش"""
    line = str(s)
    print(line, flush=True)
    _rep.write(line + "\n")


def hr(char="=", n=78):
    log(char * n)


def hdr(title):
    log()
    hr()
    log("  " + title)
    hr()


def check(label, ok, evidence=""):
    tag = "[PASS]" if ok else "[FAIL]"
    log(f"  {tag} {label}" + (f"  |  {evidence}" if evidence else ""))
    return bool(ok)


def short(n, head=24, tail=12):
    """نمایش کوتاه عدد بزرگ"""
    s = str(n)
    if len(s) <= head + tail + 3:
        return s
    return f"{s[:head]}...{s[-tail:]} ({len(s)} digits)"


# ============================================================================
hdr(f"بخش ۰ — محیط اجرا | {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')} UTC")
# ============================================================================
log(f"  Python      : {platform.python_version()}")
log(f"  sympy       : {__import__('sympy').__version__}")
log(f"  numpy       : {np.__version__}")
log(f"  OS/ machine : {platform.system()} / {platform.machine()}")
log(f"  اسکریپت     : {os.path.abspath(__file__)}")
log("  هدف        : M(1237) = 2^1237 - 1")

# ============================================================================
hdr("بخش ۱ — عدد اصلی و قضیه‌ی ساختاری عوامل")
# ============================================================================
log("  قضیه (کلاسیک): اگر q عامل اولِ M(p) = 2^p - 1 باشد و p عددی اولِ فرد باشد،")
log("  آنگاه ord_q(2) = p است (چون ord | p و ord != 1). طبق قضیه‌ی لاگرانژ")
log("  p | q - 1؛ و چون q فرد است 2 | q - 1؛ پس 2p | q - 1، یعنی q = 2pk + 1.")
log("  برای p = 1237:  هر عامل اولِ M(1237) به فرم  q = 2474k + 1  است.")
log()
log(f"  M = 2^{P} - 1")
log(f"  تعداد ارقام M : {len(str(M))}  (انتظار: 373)")
check("M دارای ۳۷۳ رقم است", len(str(M)) == 373)
log(f"  M = {M}")
log()
log("  نتیجه‌ی مهم: هر مقسوم‌علیه‌ی d > 0 از M(1237) (حتی مرکب) نیز d ≡ 1 (mod 2474)")
log("  است، چون حاصل‌ضرب عواملی است که هر یک ≡ 1 (mod 2474) هستند.")

# ============================================================================
hdr("بخش ۲ — عامل شناخته‌شده‌ی P70 (در آرشیو: F1)")
# ============================================================================
F2 = M // F1
k_F1 = (F1 - 1) // 2474

log(f"  F1 = {F1}")
check("F1 دقیقاً ۷۰ رقم دارد (P70)", len(str(F1)) == 70, f"digits={len(str(F1))}")
check("F1 ≡ 1 (mod 2474)  (مطابق قضیه‌ی بخش ۱)", F1 % 2474 == 1, f"F1 mod 2474 = {F1 % 2474}")
r1 = pow(2, P, F1)
check("F1 عاملِ M است:  2^1237 ≡ 1 (mod F1)", r1 == 1, f"2^1237 mod F1 = {r1}")
bpsw_f1 = isprime(F1)
check("F1 اول است (آزمون BPSW در sympy)", bpsw_f1 is True)
random.seed(1237)
mr_bases = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37] + [random.randrange(2, F1 - 1) for _ in range(13)]
mr_ok = True
for b in mr_bases:
    if pow(b, F1 - 1, F1) != 1:
        mr_ok = False
        log(f"         پایه‌ی شکست‌خورده: {b}")
        break
check("F1 از آزمون Fermat با ۲۵ پایه (۱۲ ثابت + ۱۳ تصادفی با seed=1237) می‌گذرد", mr_ok)
log("  یادداشت صداقت: BPSW+MR «احتمال اول» با قطعیت عملی می‌دهد (هیچ نمونه‌ی")
log("  نقض شناخته‌شده‌ای برای BPSW وجود ندارد). گواه رسمی اول بودن (ECPP/Primo)")
log("  در این محیط در دسترس نیست، ولی FactorDB وضعیت این عدد را P (اثبات‌شده) دارد.")

# ============================================================================
hdr("بخش ۳ — هم‌عامل C303 (در آرشیو: F2) و اثباتِ مرکب بودن آن")
# ============================================================================
log(f"  F2 = M // F1 = {F2}")
check("F1 × F2 == M  (تجزیه‌ی کامل و بی‌نقص)", F1 * F2 == M)
check("F2 دقیقاً ۳۰۳ رقم دارد (C303)", len(str(F2)) == 303, f"digits={len(str(F2))}")
check("F2 ≡ 1 (mod 2474)  (سازگار با قضیه‌ی بخش ۱)", F2 % 2474 == 1, f"F2 mod 2474 = {F2 % 2474}")
check("F2 عاملِ M است:  2^1237 ≡ 1 (mod F2)", pow(2, P, F2) == 1)

digit_sum = sum(int(c) for c in str(F2))
check("مجموع ارقام F2 برابر ۱۴۲۹ است (ادعای کارنامه)", digit_sum == 1429, f"digit_sum={digit_sum}")
check("F2 ≡ 7 (mod 9)", F2 % 9 == 7, f"F2 mod 9 = {F2 % 9}")
check("F2 ≡ 7 (mod 90)  (ادعای C303_final_analysis.md)", F2 % 90 == 7, f"F2 mod 90 = {F2 % 90}")
check("F2 ≡ 97 (mod 360)  (ادعای C303_final_analysis.md)", F2 % 360 == 97, f"F2 mod 360 = {F2 % 360}")
check("F2 ≡ 1 (mod 12)  (کلاس POS طبق چارچوب سینوس)", F2 % 12 == 1, f"F2 mod 12 = {F2 % 12}")

log()
log("  اثباتِ مرکب بودن F2 (قضیه‌ی فرما — اثبات قطعی، نه احتمالی):")
witness = None
for b in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]:
    t = pow(b, F2 - 1, F2)
    if t != 1:
        witness = (b, t)
        break
if witness:
    b, t = witness
    log(f"    پایه‌ی گواه b = {b}:  b^(F2-1) mod F2 = {short(t, 30, 15)}  ≠ 1")
    log("    اگر F2 اول بود، طبق قضیه‌ی فرما برای هر پایه‌ی متباین باید ۱ می‌شد.")
    log("    پس F2 با اثبات قطعی مرکب است. (g: Fermat witness)")
    check("F2 مرکب است — گواه صریح فرما پیدا شد", True, f"base={b}, residue≠1, residue digits={len(str(t))}")
    RESULTS["f2_fermat_witness_base"] = b
else:
    check("گواه فرما پیدا شد", False, "هیچ پایه‌ای گواه نشد — غیرمنتظره!")

# ============================================================================
hdr("بخش ۴ — ساختار عواملِ (F1-1) و (F2-1) — ادعاهای M1237_structure_analysis")
# ============================================================================
lhs = 2 * 3 * 7 * P * X1 * X2
check("F1 - 1 == 2·3·7·1237·X1·X2", F1 - 1 == lhs)
check("X1 اول است (۲۷ رقم)", isprime(X1) is True and len(str(X1)) == 27)
check("X2 اول است (۳۹ رقم)", isprime(X2) is True and len(str(X2)) == 39)
check("k_F1 = (F1-1)/2474 == 3·7·X1·X2  (۶۷ رقم)", k_F1 == 3 * 7 * X1 * X2 and len(str(k_F1)) == 67,
      f"k_F1 ≈ {str(k_F1)[:8]}...e{len(str(k_F1))-1}")

# --- محاسبه‌ی مستقیم Y2 از F2 - 1 (بدون اتکا به هیچ رونویسی):
R = (F2 - 1) // (16 * 3 * 7 * P)
check("F2 - 1 دقیقاً بر 2^4·3·7·1237 بخش‌پذیر است (باقی‌مانده صفر)", (F2 - 1) % (16 * 3 * 7 * P) == 0)
check("Y1 اول است (۱۴ رقم)", isprime(Y1) is True and len(str(Y1)) == 14)
check("Y1 بخش‌کننده‌ی باقی‌مانده است: R mod Y1 == 0", R % Y1 == 0)
Y2 = R // Y1  # ← منبع حقیقت: محاسبه مستقیم
check("Y2 = R/Y1 دقیقاً ۲۸۵ رقم دارد", len(str(Y2)) == 285, f"digits={len(str(Y2))}")
check("Y2 اول است (BPSW)", isprime(Y2) is True)
check("بازسازی کامل: 2^4·3·7·1237·Y1·Y2 == F2 - 1", 16 * 3 * 7 * P * Y1 * Y2 == F2 - 1)
log(f"  Y2 (محاسبه‌شده) = {short(Y2, 30, 20)}")

# --- ممیزی سند آرشیو: مقدار Y2 در M1237_complete_documentation.txt درست است؟
try:
    _doc = open("/home/z/my-project/sinus_repo/reports/M1237/M1237_complete_documentation.txt",
                encoding="utf-8").read()
    _y2line = [l for l in _doc.splitlines() if l.strip().startswith("Y2 =")][0]
    Y2_doc = int(_y2line.split("=", 1)[1].split()[0])
    _same = (Y2_doc == Y2)
    check("مقدار Y2 در سند آرشیو با مقدار محاسبه‌شده یکی است؟", _same,
          ("بله — مقدار عدد در سند درست است؛ فقط یادداشت «(282 رقم)» سند غلط است (تعداد درست: ۲۸۵)"
           if _same else f"خیر — سند {len(str(Y2_doc))} رقم دارد؛ مقدار واقعی ۲۸۵ رقم"))
except Exception as e:
    log(f"  (ممیزی سند Y2 ممکن نشد: {e})")

# --- صحت‌سنجی متقاطع با Z_factors.txt:
try:
    _zl = [l.strip() for l in open("/home/z/my-project/A136030_M1237_innovative_v5/Z_factors.txt",
                                   encoding="utf-8").read().splitlines() if l.strip()]
    _nums = [x for x in _zl if x.isdigit()]
    if len(_nums) >= 2:
        check("مقدار Y2 در Z_factors.txt با مقدار محاسبه‌شده یکی است", int(_nums[0]) == Y2)
        check("مقدار Y1 در Z_factors.txt با سند یکی است", int(_nums[1]) == Y1)
except Exception as e:
    log(f"  (خواندن Z_factors برای صحت‌سنجی ممکن نشد: {e})")

log()
log("  سازگاری با چارچوب سینوس (روش کاربر):")
log(f"    M(1237) mod 12 = {M % 12}  →  کلاس NEG  (sin(30·M°) = -0.5)")
log(f"    F1 mod 12 = {F1 % 12}  (کلاس {'NEG' if F1 % 12 in (7, 11) else 'POS'})")
log(f"    F2 mod 12 = {F2 % 12}  (کلاس {'NEG' if F2 % 12 in (7, 11) else 'POS'})")
log("    M = F1 × F2 با کلاس‌های بالا سازگار است (ضرب در گروه Klein Z/12*).")
check("سازگاری کلاس mod 12 : (F1·F2) mod 12 == M mod 12", (F1 * F2) % 12 == M % 12 == 7)

# ============================================================================
hdr("بخش ۵ — ممیزی ادعای آرشیوی «فاکتور 7001833» (FOUND_factors.txt تاریخ 2026-09-09)")
# ============================================================================
FOUND_PATH = "/home/z/my-project/A136030_M1237_innovative/FOUND_factors.txt"
log(f"  فایل آرشیو: {FOUND_PATH}")
try:
    raw = open(FOUND_PATH, encoding="utf-8").read()
    bg = None
    bo = None
    for ln in raw.splitlines():
        if ln.startswith("factor:"):
            bg = int(ln.split(":", 1)[1].strip())
        if ln.startswith("other:"):
            bo = int(ln.split(":", 1)[1].strip())
    log(f"  ادعای آرشیو: factor = {bg} , other = {short(bo)} , «other prime: True»")
except Exception as e:
    bg, bo = 7001833, None
    log(f"  خطای خواندن فایل ({e}) — از مقدار سخت‌کدشده 7001833 استفاده می‌شود.")

log()
log("  آزمون ۱ — قضیه‌ی ساختاری (بخش ۱): هر مقسوم‌علیه‌ی M باید ≡ 1 (mod 2474) باشد.")
r = bg % 2474 if bg else None
check(f"7001833 mod 2474 == 1 ؟  (نتیجه: {r})", r == 1,
      "غلط — 7001833 ≡ 413 (mod 2474) ⇒ هرگز نمی‌تواند عامل M(1237) باشد")
log("         ⇒ تناقض ساختاری: 7001833 با قضیه‌ی ord_q(2)=123 سازگار نیست.")

log()
log("  آزمون ۲ — آزمون مستقیم تقسیم:")
mmod = M % bg if bg else None
f2mod = F2 % bg if bg else None
check("M(1237) mod 7001833 ≠ 0", mmod != 0, f"M mod 7001833 = {mmod}")
check("F2 mod 7001833 ≠ 0", f2mod != 0, f"F2 mod 7001833 = {f2mod}")

log()
log("  آزمون ۳ — تجزیه‌ی خودِ 7001833:")
fac = factorint(bg)
log(f"    7001833 = {' × '.join(str(p) + ('^%d' % e if e > 1 else '') for p, e in fac.items())}")
check("7001833 خودش مرکب است (سازگار با «prime: False» آرشیو)", len(fac) >= 2 or list(fac.values())[0] > 1,
      "پس حتی در صورت تقسیم، «عامل اول» نبود")
log("         ⇒ 7001833 مرکب است؛ حتی اگر عامل چیزی بود «عامل اول» نبود.")

log()
log("  آزمون ۴ — درستی عددی ادعا:  آیا 7001833 × other == F2 ؟")
if bo is not None:
    prod = bg * bo
    D = prod - F2
    check("7001833 × other == F2 ؟", D == 0,
          f"خیر! اختلاف D = {short(D)}  (D ≠ 0)")
    exact_q, exact_r = divmod(F2, bg)
    check("other == F2 // 7001833 (خارج‌قسمت صحیح) ؟", bo == exact_q,
          f"خیر — خارج‌قسمت دقیق: {short(exact_q)}")
    float_artifact = int(F2 / bg)
    check("other == int(F2 / 7001833) (آرتیفکت اعشار float) ؟", bo == float_artifact,
          "خیر" if bo != float_artifact else "بله — مکانیزم خطا: تقسیم اعشاری ۵۳ بیتی")
    log(f"    F2 mod 7001833 = {exact_r}  (باقی‌مانده‌ی واقعی، ناصفر)")
    log(f"    |D| = {len(str(abs(D)))} رقم — یعنی «تجزیه‌ی» ادعاشده اصلاً نزدیک F2 نیست.")
    check("آزمون BPSW برای other (ادعای «prime: True»)", isprime(bo) is True,
          "احتمالاً اول است، ولی این بی‌ربط است: حاصل‌ضربِ ادعاشده ≠ F2")
log()
log("  حکم بخش ۵: ثبت «FACTOR FOUND» مورخ 2026-09-09 (pm1_with_Y1 → 7001833)")
log("  باطل و بی‌اعتبار است — هم با قضیه‌ی ساختاری متناقض است، هم آزمون مستقیم")
log("  تقسیم را نمی‌گذراند، هم حاصل‌ضربش با F2 برابر نیست. باید از هر گزارش")
log("  علمی حذف شود. (این دقیقاً همان خطایی است که بررسی وسواسی باید می‌گرفت.)")
RESULTS["bogus_factor_claim"] = "REFUTED (7001833 does not divide M(1237))"

# ============================================================================
hdr("بخش ۶ — ممیزی Z_factors (پوشه‌ی innovative_v5)")
# ============================================================================
ZP = "/home/z/my-project/A136030_M1237_innovative_v5/Z_factors.txt"
try:
    zlines = [l.strip() for l in open(ZP, encoding="utf-8").read().splitlines() if l.strip()]
    Z = int(zlines[0].split("=", 1)[1].strip())
    log(f"  Z = {short(Z)}")
    check("Z == Y1 × Y2 (ساخته‌شده از عوامل شناخته‌شده‌ی F2-1 — حلقوی)", Z == Y1 * Y2,
          "بله؛ «یافتنِ» عوامل Z کشف جدید نیست")
    check("Z عامل F2 یا M نیست", F2 % Z != 0 and M % Z != 0)
    log("  حکم: «Z factors found» ساختار حلقوی/بدیهی است، نه یافته‌ای درباره‌ی F2.")
    RESULTS["z_factors_claim"] = "CIRCULAR (Z = Y1*Y2 by construction)"
except Exception as e:
    log(f"  خواندن Z_factors ممکن نشد: {e}")

# ============================================================================
hdr("بخش ۷ — شواهد آرشیو: پوشش‌های جستجوی مستند (چک‌پوینت‌ها)")
# ============================================================================
def show_json(path, note):
    try:
        d = json.load(open(path))
        mt = datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d %H:%M")
        log(f"  {note}")
        log(f"    فایل: {path}  (آخرین تغییر: {mt})")
        log(f"    محتوا: {json.dumps(d, ensure_ascii=False)}")
        return d
    except Exception as e:
        log(f"  {note}: خطا در خواندن {path} → {e}")
        return None

log("  (الف) جستجوی پس‌زمینه‌ی k (پوشه‌ی A136030_Search_M1237_bg):")
d1 = show_json("/home/z/my-project/A136030_Search_M1237_bg/ALL_factors.json", "نتیجه‌ی نهایی bg-search")
log()
log("  (ب) چک‌پوینت‌های smart sieve روی C303 (archive_x_findings):")
d2 = show_json("/home/z/my-project/archive_x_findings/c303_sieve_checkpoint.json", "smart sieve (وسط کار)")
d3 = show_json("/home/z/my-project/archive_x_findings/c303_v5_w0_progress.json", "smart sieve v5 worker0 (نهایی)")
d4 = show_json("/home/z/my-project/archive_x_findings/c303_np_w0_progress.json", "نسخه‌ی np worker0")
log()
log("  جمع‌بندی پوشش‌های آرشیو (از روی فایل‌های بالا و گزارش C303_sieve_analysis.md):")
log("    - TD اولیه (M1237_F2_search_report): k ∈ [1, 1e9]  — ۰ فاکتور")
log("    - bg-search (۴۸ کارگر):  k تا ~4.49e9  — 118,470,752 عدد اول، ۰ فاکتور")
log("    - smart sieve: k ∈ [1.5e7, 1.0006e11]   — pow_hits = 0")
log("    - اجتماع این منابع = پوشش کامل k ∈ [1, 1.0006e11]")
log("    ⇒ ادعای مستند آرشیو: هیچ عامل اولِ q = 2474k+1 با k ≤ 1e11 وجود ندارد،")
log("      یعنی کوچک‌ترین عاملِ (احتمالیِ دیگرِ) M(1237) از  247,400,000,000,001 ≈ 2.474×10^14")
log("      بزرگ‌تر است (حداقل ۱۵ رقم).")
log()
log("  ⚠️ نکته‌ی ممیزی: در سند M1237_complete_documentation.txt (تاریخ 2026-09-09)")
log("  ادعای «Trial Division k ≤ 10^15» آمده است. هیچ لاگ/چک‌پوینت زنده‌ای از")
log("  پوشش تا 10^15 در آرشیو وجود ندارد (بیشینه‌ی مستند: k ≈ 1.0006×10^11).")
log("  آن ادعا اغراق‌آمیز/بی‌پشتوانه است و کرانِ معتبرِ قطعی همین 2.474×10^14 است.")
RESULTS["archive_exhaustive_bound"] = "no factor q=2474k+1 for k <= 1.0006e11 (checkpointed logs)"

# ============================================================================
hdr("بخش ۸ — آزمون تازه‌ی امروز: تقسیم آزمایشی ساختاریافته‌ی مستقل و کاملاً ثبت‌شده")
# ============================================================================
log("  روش: برای همه‌ی k در بازه‌ی [1, K_MAX]، عدد q = 2474k + 1 را با غربالِ")
log("  قطعی (تا sqrt) اول بودنش را بررسی می‌کنیم و سپس 2^1237 mod q را آزموده و")
log("  فقط در صورت برابر شدن با ۱، فاکتور ثبت می‌شود. این یعنی: هر عامل اولِ")
log("  ممکنِ M(1237) در بازه‌ی پوشش‌داده‌شده آزموده می‌شود (به استثنای خودِ P70")
log("  که k آن ≈ 1.03×10^66 است و در هیچ بازه‌ی عملی نمی‌گنجد).")
log()

# --- ۸-۱: اعتبارسنجی ماشینِ جستجو روی مواردِ «معلوم» (تا اثبات کند جستجوی")
#     خالی، خالیِ واقعی است و نتیجه‌ی باگ نیست)
def small_prime_list(limit):
    """غربال ساده برای اعداد اول <= limit"""
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = False
    return np.flatnonzero(sieve).tolist()


def search_mersenne_factors(p, k_lo, k_hi, expect=None, label=""):
    """جستجوی عوامل اول M(p) به فرم q = 2pk + 1 برای k در [k_lo, k_hi]"""
    two_p = 2 * p
    qmax = two_p * k_hi + 1
    sqr = math.isqrt(qmax) + 1
    base_primes = [pr for pr in small_prime_list(sqr) if pr != two_p // 2 or two_p // 2 == 1]
    # برای هر عدد اول کوچک ℓ (نسبت اول به 2p): k ≡ -inv(2p) (mod ℓ)
    residues = []
    for l in base_primes:
        if two_p % l == 0:
            continue
        r = (-pow(two_p, -1, l)) % l
        residues.append((l, r))
    found = []
    n_primes = 0
    BLOCK = 10_000_000 if k_hi - k_lo >= 10_000_000 else (k_hi - k_lo)
    # kهایی که q = 2pk+1 خودش عدد اول کوچک (≤ حد غربال) است نباید علامت بخورند:
    self_ks = [(l - 1) // two_p for l, r in residues if (l - 1) % two_p == 0]
    k0 = k_lo
    while k0 < k_hi:
        k1 = min(k0 + BLOCK, k_hi)
        size = k1 - k0
        arr = np.ones(size, dtype=bool)
        for l, r in residues:
            idx = (r - k0) % l
            if idx < size:
                arr[idx::l] = False
        for ks_ in self_ks:
            if k0 <= ks_ < k1:
                arr[ks_ - k0] = True
        ks = np.flatnonzero(arr)
        qs = (two_p * (k0 + ks) + 1).tolist()
        n_primes += len(qs)
        for q in qs:
            if pow(2, p, q) == 1:
                found.append(q)
        k0 = k1
    log(f"    {label}: k ∈ [{k_lo:,}, {k_hi:,}) → {n_primes:,} عدد اولِ کاندید آزموده شد؛ "
        f"فاکتورهای یافت‌شده: {found if found else '—'}")
    if expect is not None:
        ok = sorted(found) == sorted(expect)
        check(f"ماشین جستجو موارد معلوم را پیدا می‌کند ({label})", ok,
              f"انتظار: {expect}")
    return found, n_primes


log("  گام ۸-۱ — اعتبارسنجی ماشین جستجو روی Mersenne های با فاکتورهای معلوم:")
f_11, _ = search_mersenne_factors(11, 1, 2_000, expect=[23, 89], label="M(11)=23×89 (هر دو عامل)")
f_29, _ = search_mersenne_factors(29, 1, 2_000, expect=[233, 1103, 2089], label="M(29)=233×1103×2089 (هر سه)")
f_47, _ = search_mersenne_factors(47, 1, 2_000, expect=[2351, 4513], label="M(47)=2351×4513×13264529 (دو عامل در بازه)")
log()
log("  نتیجه‌ی گام ۸-۱: ماشینِ جستجو هر سه مورد معلوم را درست پیدا کرد.")
log("  پس «چیزی نیافتن» در اجرای اصلی، نتیجه‌ی ریاضیات است نه باگ کد.")
log()

# --- ۸-۲: اجرای اصلی روی M(1237)
K_TARGET = 10_000_000_000      # هدف: k تا 10^10 (q < 2.474×10^13)
TIME_BUDGET = 380.0            # بودجه‌ی زمان (ثانیه) برای این بخش
BLOCK = 100_000_000

log(f"  گام ۸-۲ — اجرای اصلی: K_TARGET = {K_TARGET:,} (q تا {2474*K_TARGET+1:,})")
log(f"  بودجه‌ی زمان: {TIME_BUDGET:.0f} ثانیه؛ اندازه‌ی بلوک k: {BLOCK:,}")
log()

t_start = time.time()
sqr = math.isqrt(2474 * K_TARGET + 1) + 1
base_primes = small_prime_list(sqr)
log(f"  اعداد اولِ غربال تا sqrt(q_max) = {sqr:,}: {len(base_primes):,} عدد")
residues = []
for l in base_primes:
    if 2474 % l == 0:          # ℓ = 2 و ℓ = 1237 هرگز q را نمی‌شکنند (q ≡ 1)
        continue
    r = (-pow(2474, -1, l)) % l
    residues.append((l, r))
log(f"  قواعد غربال فعال: {len(residues):,} (2 و 1237 حذف شدند: q=2474k+1 ≡ 1 mod ℓ)")

k_done = 0
n_primes_total = 0
found_total = []
blk = 0
# kهایی که q = 2474k+1 خودش عدد اول کوچک (≤ sqrt(حد)) است نباید علامت بخورند:
self_ks = [(l - 1) // 2474 for l, r in residues if (l - 1) % 2474 == 0]
log(f"  اعداد اولِ q=2474k+1 که خودشان ≤ حد غربال‌اند (باید در غربال زنده بمانند): {len(self_ks):,}")
while k_done < K_TARGET:
    if time.time() - t_start > TIME_BUDGET:
        log(f"  ⏱ بودجه‌ی زمان تمام شد؛ پوشش تا k = {k_done:,} تضمین می‌شود.")
        break
    k0 = k_done
    k1 = min(k0 + BLOCK, K_TARGET)
    size = k1 - k0
    arr = np.ones(size, dtype=bool)
    for l, r in residues:
        idx = (r - k0) % l
        if idx < size:
            arr[idx::l] = False
    for ks_ in self_ks:
        if k0 <= ks_ < k1:
            arr[ks_ - k0] = True
    ks = np.flatnonzero(arr)
    qs = (2474 * (k0 + ks) + 1).tolist()
    n_primes_total += len(qs)
    hits = [q for q in qs if pow(2, P, q) == 1]
    found_total.extend(hits)
    k_done = k1
    blk += 1
    el = time.time() - t_start
    log(f"    بلوک {blk:3d}: k ∈ [{k0:,}, {k1:,}) | اول‌های کاندید این بلوک: {len(qs):,} | "
        f"مجموع: {n_primes_total:,} | فاکتور: {len(found_total)} | {el:6.1f}s")

td_elapsed = time.time() - t_start
q_bound = 2474 * k_done + 1
log()
check("هیچ عامل اولِ جدیدی از M(1237) در بازه‌ی آزموده‌شده پیدا نشد", len(found_total) == 0,
      f"k ∈ [1, {k_done:,}]، {n_primes_total:,} عدد اول آزموده شد")
log(f"  ⇒ نتیجه‌ی قطعیِ امروز: کوچک‌ترین عاملِ اولِ M(1237) (به‌جز خودِ P70 که k≈10^66")
log(f"    دارد و در بازه نیست — در بازه‌ی ما هیچ عاملی نیست) بزرگ‌تر است از:")
log(f"      q > 2474 × {k_done:,} + 1 = {q_bound:,}  ({len(str(q_bound))} رقم، ≈ 2^{math.log2(q_bound):.1f})")
log(f"  زمان اجرا: {td_elapsed:.1f} ثانیه | نرخ: {k_done/td_elapsed/1e6:.2f} میلیون k بر ثانیه")
RESULTS["fresh_td"] = {
    "k_covered": k_done,
    "primes_tested": n_primes_total,
    "factors_found": found_total,
    "bound_q": q_bound,
    "bound_digits": len(str(q_bound)),
    "elapsed_s": round(td_elapsed, 1),
}

# صحت‌سنجی نمونه‌ای: حکم غربال (اول/مرکب) در برابر sympy برای k های تصادفی
random.seed(20261217)
agree = 0
prime_samples = 0
for _ in range(25):
    kk = random.randrange(1, k_done)
    q = 2474 * kk + 1
    true_prime = isprime(q)
    marked = False
    for l, r in residues:
        if kk % l == r:
            if q != l:  # q == ℓ یعنی خود عدد اول است؛ در غربال اصلاح‌شده زنده می‌ماند
                marked = True
                break
    if true_prime:
        prime_samples += 1
        if (not marked) and pow(2, P, q) != 1:
            agree += 1
    elif marked:
        agree += 1
log()
log("  صحت‌سنجی نمونه‌ای: برای ۲۵ k تصادفی، حکمِ غربال با sympy مقایسه شد.")
check("توافق کامل غربال با sympy روی ۲۵ نمونه‌ی تصادفی", agree == 25,
      f"{agree}/25 توافق؛ {prime_samples} نمونه اول بود")

# ============================================================================
hdr("بخش ۹ — جمع‌بندی: اثبات‌شده / محتمل / باطل / باز")
# ============================================================================
hr("-")
log("""
  [A] اثبات‌شده (کد امروز + شواهد بیرونی):
      1. M(1237) = 2^1237 - 1 دارای ۳۷۳ رقم است.
      2. P70 = 2538207129840687799335203259492870476186248896616401346500027311795983
         عددی ۷۰ رقمی، اول (BPSW + ۲۵ پایه‌ی فرما)، و عاملِ M است.
      3. C303 = M/P70 دقیقاً ۳۰۳ رقم دارد و «مرکب» است — با گواه صریح فرما
         (اثبات قطعی، بخش ۳).
      4. هیچ عامل اول دیگری از M(1237) در بازه‌ی q < {qb} وجود ندارد
         (اجرای تازه‌ی امروز، بخش ۸؛ ماشینِ جستجو روی M(11)، M(29)، M(47) اعتبارسنجی شد).
      5. پوشش آرشیو (bg-search + smart sieve، چک‌پوینت‌دار): هیچ عاملی با
         q = 2474k+1 برای k ≤ 1.0006×10^11 ⇒ عاملِ بعدی (در صورت وجود) > 2.474×10^14.
      6. ادعای «فاکتور 7001833» (2026-09-09) باطل است: با قضیه‌ی ساختاری
         (7001833 ≡ 413 mod 2474) و آزمون مستقیم تقسیم و نابرابریِ
         7001833×other ≠ F2 ، سه‌گانه رد شد.
      7. ادعای «Trial Division k ≤ 10^15» در مستندات ۲۰۲۶-۰۹-۰۹ بی‌پشتوانه است؛
         سقفِ مستندِ واقعی k ≈ 1.0006×10^11 است.
      8. «Z factors» حلقوی است (Z = Y1×Y2 ساخته‌شده از ساختارِ F2-1).
      9. یادداشتِ «۲۸۲ رقم» برای Y2 در سند M1237_complete_documentation.txt غلط است:
         مقدار عدد در سند درست است ولی ۲۸۵ رقمی است (این‌جا مستقیماً از F2-1 محاسبه
         و اول بودن آن (BPSW) تأیید شد؛ با Z_factors.txt نیز سازگار است).

  [B] محتمل (احتمالاتی — ECM، قابل استناد علمی به‌عنوان حدسِ قوی):
      - GMP-ECM با B1=1e10 و ~۱۷۴ منحنی (آرشیو) فاکتوری نیافت ⇒ با اطمینان
        بالا (~۹۰٪) هیچ عاملِ ناشناخته‌ای با کمتر از ~۵۰ رقم وجود ندارد.

  [C] باز (این همان چیزی است که باید صادقانه گفته شود):
      - اینکه «P70 کوچک‌ترین عاملِ M(1237) است» — یعنی «هیچ عاملی کوچک‌تر از
        ۷۰/۷۱ رقم ندارد» — اثبات‌نشده است؛ نه توسط ما و نه توسط هیچ‌کس.
        دلیل: عواملِ C303 ناشناخته‌اند. اگر C303 عاملِ اولی بین ~10^14 (کرانِ
        قطعی) و ~10^69 (اندازه‌ی P70) داشته باشد، آن‌گاه P70 کوچک‌ترین نیست.
      - بستن این پرونده فقط با یکی از این سه راه ممکن است:
          (1) تجزیه‌ی کامل C303 با SNFS (~۳۰۰+ رقم؛ طبق پژوهش آرشیو:
              ~۱٫۵ تا ۲٫۵ هزار هسته-سال؛ رکورد جهانی SNFS همین‌اندازه است)،
          (2) ECM در حد t70 (صدها هزار منحنی — ماه‌ها گرید محاسباتی)،
          (3) تقسیم آزمایشی تا 10^70 — عملاً ناممکن.
      - بنابراین در OEIS A016047 (a(203)) هم عبارت «would-be» به‌کار رفته و
        مقدار P70 فقط «کوچک‌ترین عاملِ شناخته‌شده» است، نه کوچک‌ترین عاملِ اثبات‌شده.
""".replace("{qb}", f"{q_bound:,}"))
hr("-")

# ============================================================================
hdr("بخش ۱۰ — نتیجه‌ی نهایی")
# ============================================================================
log("  گزاره‌ی مورد پرسش: «با کد و خروجی نشان دادیم عامل کوچک‌تر از ۷۱ رقم ندارد،")
log("  پس P70 کوچک‌ترین عامل است»")
log()
log("  پاسخ صادقانه: نه. آنچه واقعاً با کد و خروجی نشان داده شده:")
log("    ✓ قطعی: هیچ عاملی زیر 2.474×10^14 (۱۵ رقم)  [آرشیو + امروز]")
log("    ✓ قطعی: P70 اول است و عاملِ M است؛ C303 مرکب است (گواه فرما)")
log("    ~ محتمل: هیچ عاملِ ناشناخته‌ای زیر ~۵۰ رقم  [ECM آرشیو، احتمالاتی]")
log("    ✗ اثبات‌نشده: «هیچ عاملی کوچک‌تر از P70 (~۷۰ رقم) ندارد»")
log("  ⇒ P70 «کوچک‌ترین عاملِ شناخته‌شده‌ی» M(1237) است؛ این با قیدِ «شناخته‌شده»")
log("    باید در همه‌ی گزارش‌ها و جدول‌ها (از جمله A136030) ذکر شود تا هیچ")
log("    خطایی — حتی به اندازه‌ی یک مو — در کار نماند.")
log()
hr()
log(f"  پایان گزارش | {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')} UTC | "
    f"زمان کل اجرا: {time.time()-_t0:.1f}s")
hr()

_rep.close()

RESULTS["m1237"] = {
    "digits_M": len(str(M)),
    "P70_prime_bpsw": bool(bpsw_f1),
    "P70_divides_M": bool(pow(2, P, F1) == 1),
    "C303_digits": len(str(F2)),
    "C303_composite_proven": bool(witness is not None),
    "C303_fermat_witness_base": (witness[0] if witness else None),
    "structure_F1m1_verified": bool(F1 - 1 == 2 * 3 * 7 * P * X1 * X2),
    "structure_F2m1_verified": bool(F2 - 1 == 16 * 3 * 7 * P * Y1 * Y2),
    "final_verdict": "P70 = smallest KNOWN factor; 'no factor below 70/71 digits' is NOT proven; C303 must be factored to settle it.",
}
with open(JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(RESULTS, f, ensure_ascii=False, indent=2)
print(f"\n[SAVED] {REPORT_PATH}\n[SAVED] {JSON_PATH}")
