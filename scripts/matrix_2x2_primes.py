#!/usr/bin/env python3
"""
الگوی ماتریس ۲×۲ با چهار عدد اول متوالی
========================================
ماتریس: [[p1, p2], [p3, p4]]  با p1, p2, p3, p4 اعداد اول متوالی

دترمینان = p1 * p4 - p2 * p3

پنجره‌ی کشویی:
  ماتریس ۱: [[5, 7], [11, 13]]
  ماتریس ۲: [[7, 11], [13, 17]]  (5 حذف، 17 اضافه)
  ماتریس ۳: [[11, 13], [17, 19]] (7 حذف، 19 اضافه)
  ...

به افتخار EhsanMoradMaryamAlasvandi
"""
import sys, math, json
sys.set_int_max_str_digits(100000)
from sympy import isprime, nextprime, factorint

def get_sin_class(n):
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


def main():
    # تولید پرایم‌ها
    print("=" * 100)
    print("🔢 الگوی ماتریس ۲×۲ با چهار عدد اول متوالی")
    print("=" * 100)
    
    print("\nساختار ماتریس:")
    print("  | p1  p2 |")
    print("  | p3  p4 |")
    print("  دترمینان = p1 × p4 − p2 × p3")
    print()
    
    primes = []
    p = 5
    while p < 5000:
        primes.append(p)
        p = nextprime(p)
    
    LIMIT_SUM = 5000
    
    print(f"{'#':<4} {'ماتریس':<35} {'det':<10} {'|det|':<10} {'اول؟':<6} {'det%12':<8} {'sin(30·det°)':<14} {'الگوی سینوس (p1,p2,p3,p4)'}")
    print("-" * 130)
    
    results = []
    prime_det_count = 0
    composite_det_count = 0
    zero_det_count = 0
    pos_det_count = 0
    neg_det_count = 0
    
    for i in range(len(primes) - 3):
        p1, p2, p3, p4 = primes[i], primes[i+1], primes[i+2], primes[i+3]
        # محدود کنترل: برای سادگی، همه‌ی ماتریس‌ها را تولید می‌کنیم
        if p1 + p2 + p3 + p4 > LIMIT_SUM * 2:
            break
        
        # دترمینان
        det = p1 * p4 - p2 * p3
        
        # کلاس سینوس هر درایه
        c1, _, _ = get_sin_class(p1)
        c2, _, _ = get_sin_class(p2)
        c3, _, _ = get_sin_class(p3)
        c4, _, _ = get_sin_class(p4)
        
        # کلاس سینوس دترمینان
        cd, sd_val, md = get_sin_class(det)
        
        # اول بودن دترمینان
        if det == 0:
            is_p = False
            type_str = "صفر"
            zero_det_count += 1
        elif det > 0 and isprime(det):
            is_p = True
            type_str = "✅P"
            prime_det_count += 1
        elif det < 0 and isprime(-det):
            is_p = True
            type_str = "✅P̄"  # اول منفی
            prime_det_count += 1
        else:
            is_p = False
            type_str = "❌C"
            composite_det_count += 1
        
        if det > 0:
            pos_det_count += 1
        elif det < 0:
            neg_det_count += 1
        
        # نمایش ماتریس
        matrix_str = f"[[{p1}, {p2}], [{p3}, {p4}]]"
        pattern = f"{c1[:3]}+{c2[:3]}+{c3[:3]}+{c4[:3]}"
        
        # فاکتوربندی دترمینان (اگه مرکب)
        if not is_p and det != 0:
            factors = factorint(abs(det))
            factor_list = []
            for f, e in factors.items():
                factor_list.append(f"{f}^{e}" if e > 1 else str(f))
            # اگه det منفی بود
            if det < 0:
                factor_list = ['-1'] + factor_list
            factors_str = " × ".join(factor_list)
        elif is_p:
            factors_str = "اول"
        else:
            factors_str = "0"
        
        # نمایش
        sign = "+" if det >= 0 else ""
        print(f"{i+1:<4} {matrix_str:<35} {sign}{det:<9} {abs(det):<10} {type_str:<6} {md:<8} {cd}({sd_val:+.2f})    {pattern}   ← {factors_str}")
        
        results.append({
            'i': i+1,
            'p1': p1, 'p2': p2, 'p3': p3, 'p4': p4,
            'matrix': [[p1, p2], [p3, p4]],
            'det': det,
            'abs_det': abs(det),
            'is_prime_det': is_p,
            'det_mod12': md,
            'det_sin_class': cd,
            'pattern': (c1, c2, c3, c4),
            'factors': factors_str,
        })
    
    # خلاصه
    print()
    print("=" * 100)
    print("📊 خلاصه")
    print("=" * 100)
    total = len(results)
    print(f"کل ماتریس‌ها: {total}")
    print(f"  ✅ دترمینان اول (مطلق):   {prime_det_count} ({prime_det_count/total*100:.1f}%)")
    print(f"  ❌ دترمینان مرکب:         {composite_det_count} ({composite_det_count/total*100:.1f}%)")
    print(f"  ⚠️ دترمینان صفر:           {zero_det_count}")
    print(f"\nعلامت دترمینان:")
    print(f"  مثبت: {pos_det_count}")
    print(f"  منفی: {neg_det_count}")
    
    # تحلیل بر اساس علامت دترمینان
    print()
    print("=" * 100)
    print("🔍 تحلیل علامت دترمینان")
    print("=" * 100)
    
    # آیا p1*p4 - p2*p3 معمولاً منفی است؟
    # یعنی p2*p3 > p1*p4 ؟
    # اگه p1, p2, p3, p4 اول متوالی، p2*p3 یک عدد «میانی» است
    # و p1*p4 دو انتهای است.
    # برای 5,7,11,13: 5*13 = 65, 7*11 = 77 → det = -12 (منفی)
    # برای 7,11,13,17: 7*17 = 119, 11*13 = 143 → det = -24 (منفی)
    # اگه gapها برابر باشند، p1*p4 = p2*p3 (چون هندسی است)
    
    # تحلیل کلاس سینوس دترمینان
    print()
    print("=" * 100)
    print("🌊 تحلیل کلاس سینوس دترمینان")
    print("=" * 100)
    det_class_count = {}
    for r in results:
        cls = r['det_sin_class']
        if cls not in det_class_count:
            det_class_count[cls] = {'P': 0, 'C': 0, 'total': 0}
        det_class_count[cls]['total'] += 1
        if r['is_prime_det']:
            det_class_count[cls]['P'] += 1
        else:
            det_class_count[cls]['C'] += 1
    
    print(f"\n  {'کلاس':<10} {'تعداد':<8} {'اول':<8} {'مرکب':<8} {'% اول':<10}")
    print(f"  {'-'*50}")
    for cls, counts in sorted(det_class_count.items()):
        pct = counts['P'] / counts['total'] * 100 if counts['total'] > 0 else 0
        print(f"  {cls:<10} {counts['total']:<8} {counts['P']:<8} {counts['C']:<8} {pct:.1f}%")
    
    # تحلیل الگوی سینوس
    print()
    print("=" * 100)
    print("🌊 الگوی سینوس (p1, p2, p3, p4) × «دترمینان اول»")
    print("=" * 100)
    pattern_counts = {}
    for r in results:
        pattern = r['pattern']
        if pattern not in pattern_counts:
            pattern_counts[pattern] = {'P': 0, 'C': 0, 'total': 0}
        pattern_counts[pattern]['total'] += 1
        if r['is_prime_det']:
            pattern_counts[pattern]['P'] += 1
        else:
            pattern_counts[pattern]['C'] += 1
    
    print(f"\n  {'الگو':<25} {'تعداد':<8} {'اول':<8} {'مرکب':<8} {'% اول':<10}")
    print(f"  {'-'*60}")
    for pattern, counts in sorted(pattern_counts.items(), key=lambda x: -x[1]['total']):
        pct = counts['P'] / counts['total'] * 100 if counts['total'] > 0 else 0
        p_str = "+".join(pattern)
        print(f"  {p_str:<25} {counts['total']:<8} {counts['P']:<8} {counts['C']:<8} {pct:.1f}%")
    
    # ۵ مورد اول و آخر برای نمایش جزئیات
    print()
    print("=" * 100)
    print("📋 ۵ ماتریس اول با جزئیات کامل")
    print("=" * 100)
    for r in results[:5]:
        print(f"\n  ماتریس #{r['i']}:")
        print(f"    | {r['p1']:<5}  {r['p2']:<5} |")
        print(f"    | {r['p3']:<5}  {r['p4']:<5} |")
        print(f"    دترمینان = {r['p1']} × {r['p4']} - {r['p2']} × {r['p3']}")
        print(f"             = {r['p1']*r['p4']} - {r['p2']*r['p3']}")
        print(f"             = {r['det']}")
        print(f"    |det| = {r['abs_det']}")
        print(f"    اول؟ {'بله' if r['is_prime_det'] else 'نه'}")
        print(f"    det mod 12 = {r['det_mod12']}, کلاس سینوس: {r['det_sin_class']}")
        print(f"    عوامل: {r['factors']}")
    
    # ذخیره
    print()
    print("=" * 100)
    print("💾 ذخیره نتایج ...")
    print("=" * 100)
    output_path = '/home/z/my-project/download/sinus_method/matrix_2x2_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'total_matrices': total,
            'prime_det_count': prime_det_count,
            'composite_det_count': composite_det_count,
            'zero_det_count': zero_det_count,
            'pos_det_count': pos_det_count,
            'neg_det_count': neg_det_count,
            'matrices': results,
        }, f, indent=2, ensure_ascii=False, default=str)
    print(f"💾 ذخیره شد: {output_path}")


if __name__ == '__main__':
    main()
