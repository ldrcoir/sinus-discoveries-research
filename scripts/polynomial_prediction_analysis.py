#!/usr/bin/env python3
"""
پیش‌بینی‌پذیری اعداد اول با چندجمله‌ای
====================================
آیا می‌توان از چندجمله‌ای با ریشه‌های اول برای پیش‌بینی عدد اول بعدی استفاده کرد؟

ایده‌ها:
  ۱) منحنی برازش (curve fitting) به ضرایب چندجمله‌ای
  ۲) تحلیل نقاط بحرانی → آیا ریشه‌ی بعدی قابل پیش‌بینی است؟
  ۳) رابطه‌ی ضرایب با n (درجه‌ی چندجمله‌ای)
  ۴) مقایسه با مدل‌های شناخته‌شده‌ی پیش‌بینی اول (مثل Riemann R)
"""
import sys, math, json
sys.set_int_max_str_digits(500000)
from sympy import isprime, nextprime, Symbol, expand, Poly, solve, diff, Rational

import matplotlib
matplotlib.use('Agg')
import matplotlib.font_manager as fm
fm.fontManager.addfont('/usr/share/fonts/truetype/chinese/SarasaMonoSC-Bold.ttf')
fm.fontManager.addfont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')

import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Sarasa Mono SC', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
import numpy as np


def build_prime_polynomial(n_primes):
    """ساخت چندجمله‌ای با ریشه‌های n_primes عدد اول"""
    primes = []
    p = 2
    while len(primes) < n_primes:
        primes.append(p)
        p = nextprime(p)
    
    x = Symbol('x')
    poly = 1
    for p_val in primes:
        poly = poly * (x - p_val)
    poly_expanded = expand(poly)
    return primes, poly_expanded


def get_coefficients(poly_expanded):
    """استخراج ضرایب"""
    x = Symbol('x')
    p_poly = Poly(poly_expanded, x)
    return [int(c) for c in p_poly.all_coeffs()]


def analyze_coefficients_pattern():
    """
    تحلیل الگوی ضرایب به‌عنوان تابعی از n
    """
    print("=" * 80)
    print("🔍 تحلیل الگوی ضرایب به‌عنوان تابعی از n")
    print("=" * 80)
    
    results = []
    for n in range(2, 13):
        primes, poly = build_prime_polynomial(n)
        coeffs = get_coefficients(poly)
        
        # ضرایب
        e1 = -coeffs[1]  # sum of roots
        e2 = coeffs[2]   # sum of products of pairs
        en = abs(coeffs[-1])  # product
        
        # log
        log_en = math.log10(en) if en > 0 else 0
        
        # primorial
        primorial = 1
        for p in primes:
            primorial *= p
        
        results.append({
            'n': n,
            'primes': primes,
            'e1': e1,
            'e2': e2,
            'en': en,
            'log_en': log_en,
            'primorial': primorial,
        })
        
        print(f"  n={n:2d}: primes={primes}")
        print(f"        e1 (sum) = {e1}, e2 = {e2}, en (product) = {en}")
        print(f"        log10(en) = {log_en:.2f}, primorial = {primorial}")
    
    return results


def test_prediction_models():
    """
    تست مدل‌های پیش‌بینی:
      ۱) مدل ۱: رابطه‌ی e1 با n  →  آیا می‌توان e1(n+1) را از e1(n) پیش‌بینی کرد؟
      ۲) مدل ۲: رابطه‌ی en با primorial
      ۳) مدل ۳: ریشه‌ی بعدی را از روی ضرایب بتوان پیش‌بینی کرد؟
    """
    print("\n" + "=" * 80)
    print("📊 تست مدل‌های پیش‌بینی")
    print("=" * 80)
    
    results = analyze_coefficients_pattern()
    
    # ۱) رابطه‌ی e1 با n
    print("\n" + "-" * 80)
    print("مدل ۱: پیش‌بینی e1(n+1) از روی e1(n)")
    print("-" * 80)
    print(f"  {'n':<5} {'e1':<10} {'p_n+1 (پرایم بعدی)':<20} {'p_n+1 پیش‌بینی (e1(n+1) - e1(n))':<30}")
    print(f"  " + "-" * 70)
    
    for i in range(len(results) - 1):
        r = results[i]
        r_next = results[i+1]
        e1_diff = r_next['e1'] - r['e1']
        actual_next_prime = r_next['primes'][-1]
        print(f"  {r['n']:<5} {r['e1']:<10} {actual_next_prime:<20} {e1_diff:<30}")
    
    # ۲) مدل پیش‌بینی: p_n+1 ≈ e1(n+1) - e1(n)
    print("\n" + "-" * 80)
    print("مدل ۲: پیش‌بینی p_n از e1(n) - e1(n-1)")
    print("-" * 80)
    print(f"  {'n':<5} {'p_n واقعی':<15} {'p_n پیش‌بینی':<15} {'خطا':<10}")
    print(f"  " + "-" * 50)
    
    for i in range(1, len(results)):
        if i < 2:
            continue
        r_prev = results[i-1]
        r = results[i]
        predicted_p = r['e1'] - r_prev['e1']
        actual_p = r['primes'][-1]
        error = actual_p - predicted_p
        print(f"  {r['n']:<5} {actual_p:<15} {predicted_p:<15} {error:+}")
    
    # ۳) مدل: بررسی p_n+1 از ضرایب
    print("\n" + "-" * 80)
    print("مدل ۳: رابطه‌ی primorial و en")
    print("-" * 80)
    print(f"  {'n':<5} {'en (محصول ریشه‌ها)':<25} {'primorial':<25} {'نسبت'}")
    print(f"  " + "-" * 80)
    for r in results:
        ratio = r['en'] / r['primorial'] if r['primorial'] > 0 else 0
        print(f"  {r['n']:<5} {r['en']:<25} {r['primorial']:<25} {ratio:.6f}")
    
    # ۴) آیا می‌توانیم p_{n+1} را با معادلات چندجمله‌ای پیدا کنیم؟
    print("\n" + "-" * 80)
    print("مدل ۴: آزمون پیش‌بینی r بعدی با چندجمله‌ای n ریشه")
    print("-" * 80)
    
    for n_test in [3, 4, 5, 6]:
        primes_n, poly_n = build_prime_polynomial(n_test)
        actual_next = primes_n[-1]
        
        # اگه چندجمله‌ای n ریشه داریم، ریشه‌ی بعدی را با اضافه کردن x - p_{n+1} بررسی می‌کنیم
        # ولی نمی‌توانیم بدون دانستن p_{n+1} چندجمله‌ای را بسازیم
        # بنابراین این آزمون ناامیدکننده است!
        
        print(f"  n={n_test}: ریشه‌های فعلی = {primes_n}")
        print(f"    چندجمله‌ای فعلی: {str(poly_n)[:60]}{'...' if len(str(poly_n)) > 60 else ''}")
        print(f"    واقعی p_{n_test+1} = {nextprime(primes_n[-1])}")
        
        # روش پیش‌بینی: تکرار الگوی ضرایب
        # مثلاً اگه e1, e2, ..., en برای n ریشه را داریم، 
        # اگه ریشه‌ی جدید p_{n+1} را اضافه کنیم:
        #   e1(new) = e1(old) + p_{n+1}
        #   e2(new) = e2(old) + p_{n+1} * e1(old)
        #   ...
        # ولی این به p_{n+1} وابسته است!
        
        # پس نمی‌توان p_{n+1} را از ضرایب فعلی به‌تنهایی پیش‌بینی کرد
        pass
    
    return results


def analyze_critical_points_prediction():
    """
    تحلیل نقاط بحرانی — آیا ریشه‌ی بعدی قابل پیش‌بینی است؟
    """
    print("\n" + "=" * 80)
    print("🎯 تحلیل نقاط بحرانی برای پیش‌بینی")
    print("=" * 80)
    
    # برای هر چندجمله‌ای n ریشه، نقاط بحرانی n-1 تا هستند (طبق قضیه‌ی Rolle)
    # این نقاط بحرانی بین ریشه‌های متوالی هستند
    # اگه بتوانیم رابطه‌ی نقاط بحرانی با ریشه‌ها را پیدا کنیم، 
    # می‌توانیم ریشه‌ی بعدی را پیش‌بینی کنیم!
    
    for n in [3, 4, 5, 6]:
        primes, poly = build_prime_polynomial(n)
        x = Symbol('x')
        poly_d1 = diff(poly, x)
        cps = solve(poly_d1, x)
        cps_real = sorted([float(cp) for cp in cps if cp.is_real])
        
        if len(cps_real) != len(primes) - 1:
            print(f"\n  n={n}: تعداد نقاط بحرانی ({len(cps_real)}) ≠ تعداد انتظار ({len(primes)-1})")
            continue
        
        print(f"\n  n={n}: ریشه‌ها = {primes}")
        print(f"  نقاط بحرانی:")
        for i, cp in enumerate(cps_real):
            if i < len(primes) - 1:
                p_prev = primes[i]
                p_next = primes[i+1]
                mid = (p_prev + p_next) / 2
                bias = cp - mid
                # اگه نقاط بحرانی نسبت به نقاط میانی یک الگو دارند
                print(f"    بین {p_prev} و {p_next}: نقطه‌ی بحرانی = {cp:.4f}, "
                      f"نقطه‌ی میانی = {mid}, bias = {bias:+.4f}")
        
        # آیا می‌توانیم ریشه‌ی بعدی را پیش‌بینی کنیم؟
        # اگه چندجمله‌ای n ریشه داریم، و آخرین نقطه‌ی بحرانی را داریم،
        # می‌توانیم فرض کنیم که نقطه‌ی بحرانی بعدی به میانه‌ی بین ریشه‌ی آخر و ریشه‌ی بعدی نزدیک است
        # ولی باز هم به p_{n+1} نیاز داریم!
        
        if len(primes) >= 3:
            last_critical = cps_real[-1]
            last_root = primes[-1]
            # پیش‌بینی ساده: p_{n+1} ≈ 2 * last_root - last_critical
            # (اگه آخرین نقطه‌ی بحرانی در میانه‌ی بین p_n و p_{n+1} باشد)
            predicted_next = 2 * last_root - last_critical
            actual_next = nextprime(last_root)
            error = actual_next - predicted_next
            print(f"  پیش‌بینی p_{n+1}: {predicted_next:.2f} (با فرض تقارن)")
            print(f"  واقعی p_{n+1}: {actual_next}")
            print(f"  خطا: {error:+}")


def main():
    print("=" * 80)
    print("🔢 پیش‌بینی‌پذیری اعداد اول با چندجمله‌ای")
    print("=" * 80)
    
    # ۱) تحلیل الگوی ضرایب
    results = test_prediction_models()
    
    # ۲) تحلیل نقاط بحرانی
    analyze_critical_points_prediction()
    
    # نتیجه‌ی نهایی
    print("\n" + "=" * 80)
    print("📋 نتیجه‌ی نهایی")
    print("=" * 80)
    print("""
🤔 آیا می‌توان از چندجمله‌ای با ریشه‌های اول برای پیش‌بینی عدد اول بعدی استفاده کرد؟

جواب کوتاه: ❌ نه به‌طور دقیق

دلایل:
  ۱) هر چندجمله‌ای n ریشه فقط شامل n ریشه‌ی فعلی است
  ۲) اضافه کردن ریشه‌ی جدید به دانستن آن ریشه نیاز دارد (مدل دایری)
  ۳) ضرایب چندجمله‌ای با اضافه شدن هر ریشه‌ی جدید به‌طور غیرخطی تغییر می‌کنند
  ۴) نقاط بحرانی بین ریشه‌های موجود هستند، نه فراتر از آن‌ها

ولی چند کشف جالب:
  ✅ e1(n+1) - e1(n) = p_{n+1}  (این بدیهی است، چون e1 = sum of roots)
  ✅ رابطه‌ی en با primorial: en = primorial (این هم بدیهی)
  ⚠️ نقاط بحرانی از نقطه‌ی میانی به سمت راست کج می‌شوند (cب کشف شده)

پیش‌بینی‌های ممکن:
  - آیا می‌توان p_{n+1} را از n نقاط بحرانی قبلی پیش‌بینی کرد؟ (داده‌های بیشتر لازم است)
  - آیا ضرایب چندجمله‌ای n بعدی، رابطه‌ی خطی با n دارند؟ (نه — رشد نمایی)
  - آیا الگوی «کج شدن به سمت راست» نقاط بحرانی قابل پیش‌بینی است؟ (ممکن است)

نتیجه‌ی اصلی:
  چندجمله‌ای با ریشه‌های اول، برای «پیش‌بینی» مفید نیست،
  ولی برای «توصیف» الگوهای موجود در اعداد اول می‌تواند جالب باشد.
""")
    
    # ذخیره
    output_path = '/home/z/my-project/download/sinus_method/polynomial_prediction_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'results': results,
            'conclusion': 'Polynomial with prime roots cannot predict next prime directly',
        }, f, indent=2, ensure_ascii=False, default=str)
    print(f"💾 ذخیره شد: {output_path}")


if __name__ == '__main__':
    main()
