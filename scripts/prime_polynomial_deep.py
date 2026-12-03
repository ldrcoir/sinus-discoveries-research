#!/usr/bin/env python3
"""
تحلیل عمیق‌تر: ریشه‌های مشتق، نقاط بحرانی، الگوی ضرایب
======================================================
چندجمله‌ای با ریشه‌های اعداد اول — بررسی‌های پیشرفته
"""
import sys, math, json
sys.set_int_max_str_digits(200000)
from sympy import isprime, nextprime, Symbol, expand, Poly, factorint, simplify, solve, diff, Rational
from sympy import re as sym_re, im as sym_im, I

import matplotlib
matplotlib.use('Agg')
import matplotlib.font_manager as fm
fm.fontManager.addfont('/usr/share/fonts/truetype/chinese/SarasaMonoSC-Bold.ttf')
fm.fontManager.addfont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')

import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Sarasa Mono SC', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
import numpy as np


def get_sin_class(n):
    if n == 0: return 'ZERO'
    r = n % 12
    if r in (1, 5): return 'POS'
    elif r in (7, 11): return 'NEG'
    return 'OTHER'


def build_prime_polynomial(n_primes, start_prime_idx=0):
    """ساخت چندجمله‌ای با ریشه‌های n_primes عدد اول"""
    primes = []
    p = 2
    count = 0
    while count < n_primes + start_prime_idx:
        if count >= start_prime_idx:
            primes.append(p)
        p = nextprime(p)
        count += 1
    
    x = Symbol('x')
    poly = 1
    for p_val in primes:
        poly = poly * (x - p_val)
    poly_expanded = expand(poly)
    return primes, poly_expanded


def analyze_derivatives(n_primes):
    """تحلیل مشتق چندجمله‌ای — ریشه‌های مشتق بین ریشه‌های اصلی قرار دارند (قضیه‌ی Rolle)"""
    print(f"\n{'='*80}")
    print(f"📊 چندجمله‌ای {n_primes} ریشه + مشتق")
    print(f"{'='*80}")
    
    primes, poly = build_prime_polynomial(n_primes)
    x = Symbol('x')
    
    # مشتق اول
    poly_d1 = diff(poly, x)
    # ریشه‌های مشتق اول (نقاط بحرانی)
    critical_points = solve(poly_d1, x)
    critical_points_real = [cp for cp in critical_points if cp.is_real]
    
    # مرتب‌سازی
    critical_points_real = sorted([float(cp) for cp in critical_points_real])
    
    print(f"ریشه‌های اصلی: {primes}")
    print(f"نقاط بحرانی (ریشه‌های مشتق اول): {len(critical_points_real)} نقطه")
    for i, cp in enumerate(critical_points_real):
        print(f"  نقطه‌ی بحرانی #{i+1}: x ≈ {cp:.6f}")
    
    # مقایسه با نقاط میانی ریشه‌ها
    print(f"\nمقایسه با نقاط میانی ریشه‌ها:")
    if not critical_points_real:
        print(f"  ⚠️ هیچ نقطه‌ی بحرانی واقعی پیدا نشد (ممکن است همه‌ی ریشه‌های مشتق مختلط باشند)")
    else:
        for i in range(len(primes) - 1):
            mid = (primes[i] + primes[i+1]) / 2
            # نزدیک‌ترین نقطه‌ی بحرانی
            closest_cp = min(critical_points_real, key=lambda c: abs(c - mid))
            diff_from_mid = closest_cp - mid
            print(f"  بین {primes[i]} و {primes[i+1]}: نقطه‌ی میانی = {mid:.1f}, "
                  f"نزدیک‌ترین نقطه‌ی بحرانی = {closest_cp:.4f} (اختلاف = {diff_from_mid:+.4f})")
    
    return primes, poly, critical_points_real


def plot_critical_points_analysis(n_primes_list, output_path):
    """رسم تحلیل نقاط بحرانی"""
    fig, axes = plt.subplots(2, 2, figsize=(16, 12), constrained_layout=True)
    fig.suptitle('تحلیل چندجمله‌ای با ریشه‌های اعداد اول — نقاط بحرانی و ریشه‌های مشتق', 
                fontsize=14, fontweight='bold')
    
    # ۱) نمودار ۱: نقاط بحرانی برای چندین n
    ax = axes[0, 0]
    
    for n in n_primes_list:
        primes, poly = build_prime_polynomial(n)
        x = Symbol('x')
        poly_d1 = diff(poly, x)
        cps = solve(poly_d1, x)
        cps_real = sorted([float(cp) for cp in cps if cp.is_real])
        
        # نقاط میانی
        mids = [(primes[i] + primes[i+1]) / 2 for i in range(len(primes) - 1)]
        
        # اختلاف نقاط بحرانی از نقاط میانی
        if len(cps_real) == len(mids):
            diffs = [cps_real[i] - mids[i] for i in range(len(mids))]
            ax.plot(range(len(mids)), diffs, 'o-', label=f'n={n} ({len(primes)} prime roots)')
    
    ax.axhline(y=0, color='k', linewidth=0.5)
    ax.set_xlabel('اندیس نقطه‌ی بحرانی')
    ax.set_ylabel('اختلاف از نقطه‌ی میانی')
    ax.set_title('اختلاف نقاط بحرانی از نقاط میانی ریشه‌ها')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # ۲) نمودار ۲: فاصله‌ی نقاط بحرانی از نقطه‌ی میانی به‌عنوان تابعی از n
    ax = axes[0, 1]
    
    max_diffs = []
    ns_plotted = []
    for n in range(2, 12):
        primes, poly = build_prime_polynomial(n)
        x = Symbol('x')
        poly_d1 = diff(poly, x)
        cps = solve(poly_d1, x)
        cps_real = sorted([float(cp) for cp in cps if cp.is_real])
        mids = [(primes[i] + primes[i+1]) / 2 for i in range(len(primes) - 1)]
        
        if len(cps_real) == len(mids):
            diffs = [abs(cps_real[i] - mids[i]) for i in range(len(mids))]
            max_diffs.append(max(diffs))
            ns_plotted.append(n)
    
    ax.plot(ns_plotted, max_diffs, 'ro-', linewidth=2)
    ax.set_xlabel('تعداد ریشه‌های اول (n)')
    ax.set_ylabel('بیشترین اختلاف از نقطه‌ی میانی')
    ax.set_title('انحراف نقاط بحرانی از نقاط میانی (با افزایش n)')
    ax.grid(True, alpha=0.3)
    
    # ۳) نمودار ۳: ضرایب چندجمله‌ای
    ax = axes[1, 0]
    
    for n in n_primes_list:
        primes, poly = build_prime_polynomial(n)
        x = Symbol('x')
        p_poly = Poly(poly, x)
        coeffs = [int(c) for c in p_poly.all_coeffs()]
        
        # نرمال‌سازی با log
        abs_coeffs = [abs(c) for c in coeffs]
        if max(abs_coeffs) > 1:
            log_coeffs = [math.log10(c) if c > 0 else -math.log10(abs(c)) if c != 0 else 0 for c in coeffs]
            ax.plot(range(len(coeffs)), log_coeffs, 'o-', label=f'n={n}')
    
    ax.set_xlabel('اندیس ضریب (از x^n به x^0)')
    ax.set_ylabel('log₁₀(|ضریب|)')
    ax.set_title('ضرایب چندجمله‌ای با ریشه‌های اول (log scale)')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # ۴) نمودار ۴: مقایسه‌ی ضرایب با primorial
    ax = axes[1, 1]
    
    primorials = []
    sums = []
    products = []
    ns_data = list(range(2, 11))
    
    for n in ns_data:
        primes, _ = build_prime_polynomial(n)
        primorial = 1
        for p in primes:
            primorial *= p
        primorials.append(primorial)
        sums.append(sum(primes))
        products.append(primorial)
    
    ax.semilogy(ns_data, primorials, 'go-', linewidth=2, label='primorial (product)')
    ax.semilogy(ns_data, sums, 'bs-', linewidth=2, label='sum of primes')
    ax.set_xlabel('n (تعداد ریشه‌ها)')
    ax.set_ylabel('مقدار (log scale)')
    ax.set_title('مجموع و حاصل‌ضرب اولین n عدد اول')
    ax.legend()
    ax.grid(True, alpha=0.3, which='both')
    
    plt.savefig(output_path, dpi=120, bbox_inches='tight')
    print(f"\n💾 نمودار ذخیره شد: {output_path}")


def analyze_special_polynomial():
    """تحلیل چندجمله‌ای ویژه — ریشه‌های {2,3,5,7,11,13} = اولین 6 پرایم"""
    print("\n" + "=" * 80)
    print("🎯 تحلیل ویژه: چندجمله‌ای با ریشه‌های {2, 3, 5, 7, 11, 13}")
    print("=" * 80)
    
    primes, poly = build_prime_polynomial(6)
    x = Symbol('x')
    print(f"\nریشه‌ها: {primes}")
    print(f"چندجمله‌ای: {poly}")
    
    # ضرایب
    p_poly = Poly(poly, x)
    coeffs = [int(c) for c in p_poly.all_coeffs()]
    print(f"ضرایب: {coeffs}")
    
    # فرمول‌های Vieta
    print(f"\n📌 فرمول‌های Vieta:")
    print(f"  e1 = sum(primes) = {sum(primes)}")
    print(f"  e2 = sum(p_i * p_j) = {coeffs[2]} (ضریب x^4)")
    print(f"  e3 = sum(p_i * p_j * p_k) = {coeffs[3] * (-1)**3} (ضریب x^3)")
    print(f"  e6 = product = {coeffs[-1] * (-1)**6} (primorial 6)")
    
    # ارزیابی در نقاط خاص
    print(f"\n📊 ارزیابی در نقاط خاص:")
    special_points = [0, 1, -1, 2, 4, 6, math.e, math.pi]
    for sp in special_points:
        val = float(poly.subs(x, sp))
        print(f"  P({sp:.4f}) = {val:.6f}")
    
    # ریشه‌های دوم (دوگان)
    print(f"\n🎨 چندجمله‌ای دوگان (نقاط بحرانی):")
    poly_d1 = diff(poly, x)
    p_d1_poly = Poly(poly_d1, x)
    coeffs_d1 = [int(c) for c in p_d1_poly.all_coeffs()]
    print(f"  P'(x) ضرایب: {coeffs_d1}")
    
    cps = solve(poly_d1, x)
    cps_real = sorted([float(cp) for cp in cps if cp.is_real])
    print(f"  نقاط بحرانی: {cps_real}")
    
    # نسبت نقاط بحرانی به نقاط میانی
    print(f"\n  نسبت نقاط بحرانی به نقاط میانی:")
    for i, cp in enumerate(cps_real):
        if i < len(primes) - 1:
            mid = (primes[i] + primes[i+1]) / 2
            ratio = cp / mid
            print(f"    cp={cp:.4f}, mid={mid}, ratio = {ratio:.6f}")
    
    return poly, cps_real


def main():
    print("=" * 80)
    print("🔢 تحلیل عمیق چندجمله‌ای با ریشه‌های اعداد اول")
    print("=" * 80)
    
    # ۱) تحلیل مشتق‌ها
    for n in [3, 4, 5, 6, 7]:
        analyze_derivatives(n)
    
    # ۲) تحلیل ویژه
    analyze_special_polynomial()
    
    # ۳) رسم نمودارهای تحلیلی
    output_path = '/home/z/my-project/download/sinus_method/prime_polynomial_deep_analysis.png'
    plot_critical_points_analysis([3, 4, 5, 6, 7], output_path)
    
    print("\n" + "=" * 80)
    print("✅ تحلیل کامل شد!")
    print("=" * 80)


if __name__ == '__main__':
    main()
