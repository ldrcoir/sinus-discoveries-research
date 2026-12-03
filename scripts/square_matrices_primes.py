#!/usr/bin/env python3
"""
ماتریس‌های مربعی n×n با اعداد اول متوالی + ترانهاده
====================================================
۱) n = 2, 3, 4, 5 ماتریس با n² عدد اول متوالی
۲) دترمینان هر ماتریس
۳) دترمینان ترانهاده (باید مساوی دترمینان اصلی باشد)
۴) الگوی سینوس دترمینان
۵) بررسی اختلاف دترمینان اصلی و ترانهاده (باید صفر باشد)
"""
import sys, math, json
sys.set_int_max_str_digits(200000)
from sympy import isprime, nextprime, Matrix, factorint

def get_sin_class(n):
    if n == 0:
        return ('ZERO', 0.0, 0)
    r = n % 12
    if r in (1, 5):  return ('POS', +0.5, r)
    elif r in (7, 11): return ('NEG', -0.5, r)
    elif r == 0:    return ('ZERO', 0.0, r)
    elif r == 3:    return ('UNIT', -1.0, r)
    elif r == 9:    return ('UNIT', +1.0, r)
    elif r == 2:    return ('IRR', +math.sqrt(3)/2, r)
    elif r == 10:   return ('IRR', -math.sqrt(3)/2, r)
    elif r == 4:    return ('IRR', +math.sqrt(3)/2, r)
    elif r == 8:    return ('IRR', -math.sqrt(3)/2, r)
    return ('?', 0, r)


def show_matrix(M, name="M"):
    """نمایش ماتریس به‌صورت زیبا"""
    rows = M.shape[0]
    cols = M.shape[1]
    print(f"\n  {name} = ")
    for i in range(rows):
        row_str = "  | "
        for j in range(cols):
            row_str += f"{int(M[i, j]):<8}"
        row_str += "|"
        print(row_str)


def analyze_matrix_n(n, primes, window_start, num_matrices=10):
    """تحلیل ماتریس‌های n×n با اعداد اول متوالی"""
    print(f"\n{'='*100}")
    print(f"📐 ماتریس‌های {n}×{n} با {n*n} عدد اول متوالی")
    print(f"{'='*100}")
    
    results = []
    
    for mat_idx in range(num_matrices):
        start = window_start + mat_idx  # هر ماتریس ۱ عدد جلو می‌رود
        if start + n*n > len(primes):
            break
        
        # ساخت ماتریس n×n با اعداد اول متوالی
        entries = primes[start:start + n*n]
        M = Matrix(n, n, entries)
        # ترانهاده
        MT = M.T
        
        # دترمینان
        det = int(M.det())
        det_T = int(MT.det())
        diff = det - det_T
        
        # کلاس سینوس دترمینان
        cd, sd_val, md = get_sin_class(det)
        
        # اول بودن دترمینان (مطلق)
        abs_det = abs(det)
        if abs_det == 0:
            is_p = False
            type_str = "صفر"
        elif isprime(abs_det):
            is_p = True
            type_str = "✅P"
        else:
            is_p = False
            type_str = "❌C"
        
        # عوامل دترمینان
        if abs_det == 0:
            factors_str = "0"
        elif is_p:
            factors_str = "اول"
        else:
            factors = factorint(abs_det)
            factor_list = []
            for f, e in factors.items():
                factor_list.append(f"{f}^{e}" if e > 1 else str(f))
            if det < 0:
                factor_list = ['-1'] + factor_list
            factors_str = " × ".join(factor_list)
        
        # نمایش
        print(f"\n  📊 ماتریس #{mat_idx+1} (از p_{start+1} = {entries[0]}):")
        show_matrix(M, f"M_{mat_idx+1}")
        
        # محاسبه‌ی جزئی
        calc_str = f"     ورودی‌ها: {entries}"
        print(calc_str)
        print(f"     دترمینان = {det}")
        print(f"     |det| = {abs_det}")
        print(f"     اول؟ {type_str}")
        print(f"     عوامل: {factors_str}")
        print(f"     det mod 12 = {md}, کلاس سینوس: {cd} (sin(30·det°) = {sd_val:+.2f})")
        
        # ترانهاده
        print(f"\n     ترانهاده M^T:")
        show_matrix(MT, f"M_{mat_idx+1}^T")
        print(f"     دترمینان ترانهاده = {det_T}")
        print(f"     اختلاف det(M) - det(M^T) = {diff}  {'✅ (همان‌طور که انتظار می‌رفت)' if diff == 0 else '❌ خطا!'}")
        
        # ذخیره
        results.append({
            'idx': mat_idx + 1,
            'start_prime': entries[0],
            'entries': entries,
            'matrix': [[int(M[i, j]) for j in range(n)] for i in range(n)],
            'matrix_transpose': [[int(MT[i, j]) for j in range(n)] for i in range(n)],
            'det': det,
            'det_transpose': det_T,
            'diff': diff,
            'abs_det': abs_det,
            'is_prime': is_p,
            'type': type_str,
            'det_mod12': md,
            'det_sin_class': cd,
            'factors': factors_str,
        })
    
    return results


def main():
    print("=" * 100)
    print("🔢 ماتریس‌های مربعی با اعداد اول متوالی + ترانهاده")
    print("=" * 100)
    print("\nنکته‌ی مهم: دترمینان ماتریس و ترانهاده‌اش همیشه مساوی است (det(M) = det(M^T))")
    print("این یک قضیه‌ی کلاسیک جبر خطی است که ما آن را به‌صورت تجربی بررسی می‌کنیم.")
    
    # تولید پرایم‌ها
    print("\n⚙️  تولید پرایم‌ها...")
    primes = []
    p = 2
    while p < 5000:
        primes.append(p)
        p = nextprime(p)
    print(f"   تعداد پرایم: {len(primes)}")
    
    all_results = {}
    
    # ماتریس ۲×۲
    all_results['2x2'] = analyze_matrix_n(2, primes, window_start=0, num_matrices=5)
    
    # ماتریس ۳×۳
    all_results['3x3'] = analyze_matrix_n(3, primes, window_start=0, num_matrices=5)
    
    # ماتریس ۴×۴
    all_results['4x4'] = analyze_matrix_n(4, primes, window_start=0, num_matrices=3)
    
    # ماتریس ۵×۵
    all_results['5x5'] = analyze_matrix_n(5, primes, window_start=0, num_matrices=2)
    
    # خلاصه‌ی کلی
    print("\n" + "=" * 100)
    print("📊 خلاصه‌ی کلی")
    print("=" * 100)
    print(f"\n  {'اندازه':<8} {'ماتریس‌ها':<12} {'اول (P)':<10} {'مرکب (C)':<10} {'صفر':<6} {'% اول':<10}")
    print(f"  {'-'*60}")
    
    for size, results in all_results.items():
        total = len(results)
        p_count = sum(1 for r in results if r['is_prime'])
        c_count = sum(1 for r in results if not r['is_prime'] and r['abs_det'] != 0)
        z_count = sum(1 for r in results if r['abs_det'] == 0)
        pct = p_count / total * 100 if total > 0 else 0
        print(f"  {size:<8} {total:<12} {p_count:<10} {c_count:<10} {z_count:<6} {pct:.1f}%")
    
    # بررسی قضیه‌ی ترانهاده
    print("\n" + "=" * 100)
    print("✅ بررسی قضیه‌ی ترانهاده (det(M) = det(M^T))")
    print("=" * 100)
    all_match = True
    for size, results in all_results.items():
        for r in results:
            if r['diff'] != 0:
                print(f"  ❌ {size} ماتریس #{r['idx']}: diff = {r['diff']}")
                all_match = False
    if all_match:
        total_count = sum(len(r) for r in all_results.values())
        print(f"  ✅ همه‌ی {total_count} ماتریس: det(M) = det(M^T) — قضیه تأیید شد!")
    
    # تحلیل کلاس سینوس دترمینان‌ها
    print("\n" + "=" * 100)
    print("🌊 کلاس سینوس دترمینان‌ها")
    print("=" * 100)
    for size, results in all_results.items():
        print(f"\n  ماتریس‌های {size}:")
        for r in results:
            print(f"    ماتریس #{r['idx']} (شروع با {r['start_prime']}): det = {r['det']}, "
                  f"mod 12 = {r['det_mod12']}, کلاس = {r['det_sin_class']}")
    
    # ذخیره
    print("\n" + "=" * 100)
    print("💾 ذخیره نتایج ...")
    print("=" * 100)
    output_path = '/home/z/my-project/download/sinus_method/square_matrices_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(all_results, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path}")
    print(f"   حجم: {__import__('os').path.getsize(output_path):,} bytes")


if __name__ == '__main__':
    main()
