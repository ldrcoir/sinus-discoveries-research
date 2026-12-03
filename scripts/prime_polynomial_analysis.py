#!/usr/bin/env python3
"""
چندجمله‌ای با ریشه‌های اعداد اول
================================
P_n(x) = (x - p_1)(x - p_2)...(x - p_n)
   = x^n - e1*x^(n-1) + e2*x^(n-2) - ... + (-1)^n * en

که در آن p_1, p_2, ..., p_n اعداد اول هستند و e_i ضرایب elementary symmetric هستند.

تحلیل‌ها:
  ۱) رسم نمودار چندجمله‌ای
  ۲) ضرایب (Vieta's formulas)
  ۳) بررسی رابطه‌ی ضرایب با مقادیر خاص (مثل π، e)
  ۴) ریشه‌های مشتق
  ۵) نقاط بحرانی
"""
import sys, math, json
sys.set_int_max_str_digits(200000)
from sympy import isprime, nextprime, Symbol, expand, Poly, factorint, Rational
from sympy import roots, solve, diff, real_roots, I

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


# تولید چندجمله‌ای با ریشه‌های اعداد اول
def build_prime_polynomial(n_primes):
    """ساخت چندجمله‌ای با ریشه‌های n_primes عدد اول"""
    primes = []
    p = 2
    while len(primes) < n_primes:
        primes.append(p)
        p = nextprime(p)
    
    x = Symbol('x')
    poly = 1
    for p in primes:
        poly = poly * (x - p)
    poly_expanded = expand(poly)
    return primes, poly_expanded


def get_coefficients(poly_expanded, n_primes):
    """استخراج ضرایب چندجمله‌ای"""
    x = Symbol('x')
    p = Poly(poly_expanded, x)
    coeffs = p.all_coeffs()
    # ضرایب از x^n به x^0
    return coeffs


def analyze_polynomial(n_primes):
    """تحلیل کامل یک چندجمله‌ای"""
    print(f"\n{'='*80}")
    print(f"📊 چندجمله‌ای با {n_primes} ریشه‌ی اول")
    print(f"{'='*80}")
    
    primes, poly = build_prime_polynomial(n_primes)
    print(f"\nریشه‌ها: {primes}")
    print(f"چندجمله‌ای: {str(poly)[:200]}{'...' if len(str(poly)) > 200 else ''}")
    
    coeffs = get_coefficients(poly, n_primes)
    print(f"\nضرایب (از x^{n_primes} به x^0):")
    for i, c in enumerate(coeffs):
        power = n_primes - i
        print(f"  x^{power}: {c}")
    
    # Vieta's formulas
    print(f"\n📌 فرمول‌های Vieta:")
    print(f"   e1 = sum(p_i) = {coeffs[1] * (-1)**1}")
    print(f"   e2 = sum(p_i * p_j) = {coeffs[2] * (-1)**2}")
    print(f"   e_{n_primes} = product(p_i) = {coeffs[-1] * (-1)**n_primes}")
    
    # بررسی برخی روابط
    sum_primes = sum(primes)
    product_primes = 1
    for p in primes:
        product_primes *= p
    
    print(f"\nمجموع اعداد اول: {sum_primes}")
    print(f"حاصل‌ضرب اعداد اول (primorial): {product_primes}")
    
    # کلاس سینوس ضرایب
    print(f"\n🌊 کلاس سینوس ضرایب:")
    for i, c in enumerate(coeffs):
        c_int = int(c)
        cls = get_sin_class(c_int)
        print(f"  x^{n_primes - i}: coeff = {c_int}, mod 12 = {c_int % 12}, کلاس = {cls}")
    
    return primes, poly, coeffs


def plot_prime_polynomial(n_primes_list, output_path):
    """رسم نمودار چندجمله‌ای‌ها"""
    fig, axes = plt.subplots(len(n_primes_list), 2, figsize=(16, 4 * len(n_primes_list)), constrained_layout=True)
    if len(n_primes_list) == 1:
        axes = axes.reshape(1, 2)
    
    fig.suptitle('چندجمله‌ای با ریشه‌های اعداد اول — P(x) = ∏(x − p_i)', fontsize=16, fontweight='bold')
    
    for idx, n in enumerate(n_primes_list):
        primes, poly = build_prime_polynomial(n)
        coeffs = get_coefficients(poly, n)
        
        # تبدیل به numpy polynomial برای ارزیابی سریع
        np_coeffs = np.array([int(c) for c in coeffs], dtype=float)
        # numpy.polyval انتظار ضرایب از بالا به پایین
        
        # ۱) نمودار اصلی با محدوده‌ی وسیع‌تر
        ax = axes[idx, 0]
        x_min = -5
        x_max = max(primes) + 5
        x = np.linspace(x_min, x_max, 1000)
        y = np.polyval(np_coeffs, x)
        
        # نرمال‌سازی برای نمایش
        y_max = max(abs(y.max()), abs(y.min()))
        if y_max > 1e6:
            y_plot = np.sign(y) * np.log1p(np.abs(y)) / np.log1p(y_max)
            ax.set_ylabel('log scale (sign * log|P(x)|)')
        else:
            y_plot = y
            ax.set_ylabel('P(x)')
        
        ax.plot(x, y_plot, 'b-', linewidth=1.5, label=f'P(x)')
        ax.axhline(y=0, color='k', linewidth=0.5)
        ax.axvline(x=0, color='k', linewidth=0.5)
        
        # نشان دادن ریشه‌ها
        for p in primes:
            ax.axvline(x=p, color='r', alpha=0.3, linestyle='--', linewidth=0.5)
            ax.plot(p, 0, 'ro', markersize=5)
        
        ax.set_xlabel('x')
        ax.set_title(f'{n} ریشه: P(x) = ∏(x − p_i), p ∈ {{{primes[0]}, ..., {primes[-1]}}}')
        ax.grid(True, alpha=0.3)
        ax.legend([f'P(x)'], loc='best')
        
        # ۲) نمودار نزدیک به ریشه‌ها (zoom)
        ax2 = axes[idx, 1]
        x_zoom = np.linspace(primes[0] - 2, primes[-1] + 2, 1000)
        y_zoom = np.polyval(np_coeffs, x_zoom)
        
        # clip برای نمایش بهتر
        y_clip_max = np.percentile(np.abs(y_zoom), 95) * 0.5
        y_zoom_clipped = np.clip(y_zoom, -y_clip_max, y_clip_max)
        
        ax2.plot(x_zoom, y_zoom_clipped, 'b-', linewidth=1.5)
        ax2.axhline(y=0, color='k', linewidth=0.5)
        
        for p in primes:
            ax2.axvline(x=p, color='r', alpha=0.3, linestyle='--', linewidth=0.5)
            ax2.plot(p, 0, 'ro', markersize=5)
            ax2.annotate(f'{p}', (p, 0), textcoords="offset points", 
                        xytext=(0, 10), ha='center', fontsize=8, color='red')
        
        ax2.set_xlabel('x')
        ax2.set_ylabel('P(x) (clipped)')
        ax2.set_title(f'نزدیک‌سازی به ریشه‌ها (ناحیه‌ی {primes[0]} تا {primes[-1]})')
        ax2.grid(True, alpha=0.3)
    
    plt.savefig(output_path, dpi=120, bbox_inches='tight')
    print(f"\n💾 نمودار ذخیره شد: {output_path}")


def analyze_coefficient_patterns():
    """تحلیل الگوی ضرایب برای چندین چندجمله‌ای"""
    print("\n" + "=" * 80)
    print("🔍 تحلیل الگوی ضرایب برای چندین چندجمله‌ای")
    print("=" * 80)
    
    results = []
    for n in range(2, 11):
        primes, poly = build_prime_polynomial(n)
        coeffs = get_coefficients(poly, n)
        coeffs_int = [int(c) for c in coeffs]
        
        # کلاس سینوس هر ضریب
        sin_classes = [get_sin_class(c) for c in coeffs_int]
        
        # تعداد POS/NEG/OTHER در ضرایب
        n_pos = sum(1 for c in sin_classes if c == 'POS')
        n_neg = sum(1 for c in sin_classes if c == 'NEG')
        n_other = sum(1 for c in sin_classes if c not in ('POS', 'NEG'))
        
        # نسبت‌های ضرایب
        if len(coeffs_int) >= 3:
            ratio1 = coeffs_int[1] / coeffs_int[0] if coeffs_int[0] != 0 else 0
            ratio2 = coeffs_int[-1] / coeffs_int[-2] if coeffs_int[-2] != 0 else 0
        
        results.append({
            'n': n,
            'primes': primes,
            'coefficients': coeffs_int,
            'sin_classes': sin_classes,
            'n_pos': n_pos,
            'n_neg': n_neg,
            'n_other': n_other,
            'sum_primes': sum(primes),
            'product_primes': int(np.prod(primes)),
        })
        
        print(f"\n  n = {n}:")
        print(f"  ریشه‌ها: {primes}")
        print(f"  ضرایب: {coeffs_int}")
        print(f"  کلاس سینوس: {sin_classes}")
        print(f"  POS: {n_pos}, NEG: {n_neg}, OTHER: {n_other}")
    
    # ذخیره
    return results


def main():
    print("=" * 80)
    print("🔢 چندجمله‌ای با ریشه‌های اعداد اول")
    print("=" * 80)
    
    # ۱) تحلیل برای n = 2 تا 6
    for n in [2, 3, 4, 5]:
        analyze_polynomial(n)
    
    # ۲) تحلیل الگوی ضرایب
    results = analyze_coefficient_patterns()
    
    # ۳) رسم نمودار برای n = 3, 4, 5, 6
    output_path = '/home/z/my-project/download/sinus_method/prime_polynomial_plots.png'
    plot_prime_polynomial([3, 4, 5, 6], output_path)
    
    # ۴) تحلیل خاص: ضرایب و اعداد اول
    print("\n" + "=" * 80)
    print("📋 تحلیل ویژه: ضرایب چندجمله‌ای و اعداد اول")
    print("=" * 80)
    
    # برای هر چندجمله‌ای، بررسی کن:
    # آیا ضرایب با اعداد اول رابطه دارند؟
    # مثلاً ضرایب برای چندجمله‌ای با ریشه‌های {2,3,5,7} = (x-2)(x-3)(x-5)(x-7)
    # = x^4 - 17x^3 + 101x^2 - 247x + 210
    # 17, 101, 247, 210 — اول یا مرکب؟
    
    for n in [3, 4, 5, 6, 7]:
        primes, poly = build_prime_polynomial(n)
        coeffs = [int(c) for c in get_coefficients(poly, n)]
        print(f"\n  n = {n}, ریشه‌ها: {primes}")
        print(f"  ضرایب: {coeffs}")
        
        # اول بودن ضرایب
        for i, c in enumerate(coeffs):
            power = n - i
            if power == 0 or power == n:
                continue  # ضریب اصلی و ثابت را بررسی نمی‌کنیم
            is_p = isprime(abs(c))
            print(f"    ضریب x^{power} = {c} — {'✅ اول' if is_p else 'مرکب' if abs(c) > 1 else 'واحد'}")
    
    # ذخیره
    output_path_json = '/home/z/my-project/download/sinus_method/prime_polynomial_analysis.json'
    with open(output_path_json, 'w', encoding='utf-8') as f:
        json.dump([{
            'n': r['n'],
            'primes': r['primes'],
            'coefficients': r['coefficients'],
            'sin_classes': r['sin_classes'],
            'n_pos': r['n_pos'],
            'n_neg': r['n_neg'],
            'sum_primes': r['sum_primes'],
            'product_primes': r['product_primes'],
        } for r in results], f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path_json}")


if __name__ == '__main__':
    main()
