#!/usr/bin/env python3
"""
آزمایش کامل: مجموع ۳ عدد اول متوالی با پنجره‌ی کشویی
=====================================================
نکات:
  ۱) پنجره‌ی کشویی (sliding window): هر بار فقط ۱ عدد حذف، ۱ عدد اضافه
     پنجره ۱: 5, 7, 11
     پنجره ۲: 7, 11, 13  (5 حذف شد، 13 اضافه شد)
     پنجره ۳: 11, 13, 17 (7 حذف شد، 17 اضافه شد)
     ...
  
  ۲) نوع سینوس هر عدد:
     - POS (+0.5): عدد ≡ 1 یا 5 (mod 12)
     - NEG (-0.5): عدد ≡ 7 یا 11 (mod 12)
  
  ۳) سینوس مجموع:
     طبق قضیه: اگر تعداد عوامل با sin=-0.5 در حاصل‌ضرب zوج باشد → sin(30·sum°) = +0.5
     ولی برای «مجموع»، قضیه‌ی سینوس مستقیماً اعمال نمی‌شود!
     برای مجموع باید:
       sum mod 12 را حساب کنیم
       sin(30·sum°) را از جدول بخوانیم
  
  ۴) سینوس «عوامل» هر مجموع (اگه مجموع اول بود، عامل خودش است؛
     اگه مرکب بود، عواملش را فاکتور می‌کنیم و سینوس هر عامل را جداگانه حساب می‌کنیم)
"""
import sys
sys.set_int_max_str_digits(100000)
from sympy import isprime, nextprime, factorint
import math

# جدول سینوس بر اساس mod 12
def get_sin_class(n):
    """کلاس سینوس عدد n را بر اساس mod 12 برمی‌گرداند"""
    r = n % 12
    if r in (1, 5):
        return ('POS', +0.5, r)
    elif r in (7, 11):
        return ('NEG', -0.5, r)
    elif r == 0:
        return ('ZERO', 0.0, r)
    elif r == 3 or r == 9:
        return ('UNIT', +1.0 if r == 9 else -1.0, r)
    elif r == 2 or r == 10:
        return ('IRR', -math.sqrt(3)/2 if r == 10 else +math.sqrt(3)/2, r)
    elif r == 4 or r == 8:
        return ('IRR', -math.sqrt(3)/2 if r == 8 else +math.sqrt(3)/2, r)
    return ('?', 0, r)


def get_sin_symbol(cls):
    """نماد سینوس"""
    return {
        'POS': '+0.5',
        'NEG': '-0.5',
        'ZERO': '0',
        'UNIT': '±1',
        'IRR': '±√3/2',
    }.get(cls, '?')


# تولید پرایم‌ها
LIMIT = 1000
primes = []
p = 5
while p < LIMIT * 5:
    primes.append(p)
    p = nextprime(p)

print("=" * 120)
print("🔢 آزمایش کامل: مجموع ۳ عدد اول متوالی (پنجره‌ی کشویی)")
print("=" * 120)
print()
print("ستون‌ها:")
print("  #     شماره‌ی پنجره")
print("  p1,p2,p3   سه عدد اول متوالی در پنجره")
print("  sin_p1, sin_p2, sin_p3   کلاس سینوس هر عدد (POS=+0.5، NEG=-0.5)")
print("  sum    مجموع p1+p2+p3")
print("  نوع    اول (P) یا مرکب (C)")
print("  sum_mod12   sum mod 12")
print("  sin(30·sum°)   مقدار سینوس مجموع")
print("  عوامل sum   اگه مرکب باشد")
print()

# header
print(f"{'#':<4} {'p1':<6}{'p2':<6}{'p3':<6} {'sin_p1':<8}{'sin_p2':<8}{'sin_p3':<8} {'sum':<8} {'نوع':<4} {'sum%12':<8} {'sin(30·sum°)':<14} {'عوامل'}")
print("-" * 120)

results = []
prime_count = 0
composite_count = 0
prime_with_neg_sum = 0
prime_with_pos_sum = 0
composite_with_neg_sum = 0
composite_with_pos_sum = 0

# شمارش ویژگی‌های سینوس عوامل
prime_neg_factor_count = 0
prime_pos_factor_count = 0

for i in range(len(primes) - 2):
    p1, p2, p3 = primes[i], primes[i+1], primes[i+2]
    s = p1 + p2 + p3
    
    if s > LIMIT:
        break
    
    # کلاس سینوس هر عدد
    c1, s1, m1 = get_sin_class(p1)
    c2, s2, m2 = get_sin_class(p2)
    c3, s3, m3 = get_sin_class(p3)
    
    # کلاس سینوس مجموع
    cs, ss, ms = get_sin_class(s)
    
    # اول یا مرکب؟
    is_p = isprime(s)
    type_str = "✅P" if is_p else "❌C"
    
    if is_p:
        prime_count += 1
        if cs == 'NEG':
            prime_with_neg_sum += 1
        elif cs == 'POS':
            prime_with_pos_sum += 1
    else:
        composite_count += 1
        if cs == 'NEG':
            composite_with_neg_sum += 1
        elif cs == 'POS':
            composite_with_pos_sum += 1
    
    # اگه مرکب بود، عواملش را پیدا کن
    factors_str = ""
    if not is_p:
        factors = factorint(s)
        factor_list = []
        for f, e in factors.items():
            if e == 1:
                factor_list.append(str(f))
            else:
                factor_list.append(f"{f}^{e}")
        factors_str = " × ".join(factor_list)
    else:
        factors_str = f"{s}"
    
    # ذخیره برای تحلیل بعدی
    results.append({
        'i': i+1,
        'p1': p1, 'p2': p2, 'p3': p3,
        'c1': c1, 'c2': c2, 'c3': c3,
        'sum': s,
        'is_prime': is_p,
        'sum_class': cs,
        'sum_mod12': ms,
        'sum_sin': ss,
        'factors_str': factors_str,
    })
    
    # چاپ ردیف
    print(f"{i+1:<4} {p1:<6}{p2:<6}{p3:<6} {c1+'('+get_sin_symbol(c1)+')':<11}{c2+'('+get_sin_symbol(c2)+')':<11}{c3+'('+get_sin_symbol(c3)+')':<11} {s:<8} {type_str:<4} {ms:<8} {cs+'('+get_sin_symbol(cs)+')':<14} {factors_str}")

# خلاصه
print()
print("=" * 120)
print("📊 خلاصه")
print("=" * 120)
total = prime_count + composite_count
print(f"کل پنجره‌ها: {total}")
print(f"  ✅ اول:   {prime_count} ({prime_count/total*100:.1f}%)")
print(f"  ❌ مرکب: {composite_count} ({composite_count/total*100:.1f}%)")

print()
print("🌊 تحلیل سینوس مجموع (sum):")
print(f"  ✅ اول با sin(30·sum°) = -0.5 (NEG): {prime_with_neg_sum}")
print(f"  ✅ اول با sin(30·sum°) = +0.5 (POS): {prime_with_pos_sum}")
print(f"  ❌ مرکب با sin(30·sum°) = -0.5 (NEG): {composite_with_neg_sum}")
print(f"  ❌ مرکب با sin(30·sum°) = +0.5 (POS): {composite_with_pos_sum}")

print()
print("📋 جدول فراوانی: «نوع مجموع» × «کلاس سینوس مجموع»")
print(f"  {'':<15} {'NEG (-0.5)':<15} {'POS (+0.5)':<15} {'دیگر':<15}")
print(f"  {'اول (P)':<15} {prime_with_neg_sum:<15} {prime_with_pos_sum:<15} {prime_count - prime_with_neg_sum - prime_with_pos_sum:<15}")
print(f"  {'مرکب (C)':<15} {composite_with_neg_sum:<15} {composite_with_pos_sum:<15} {composite_count - composite_with_neg_sum - composite_with_pos_sum:<15}")

# الگوی سینوس عوامل
print()
print("🌊 الگوی سینوس اعداد اول شرکت‌کننده (p1, p2, p3):")
pattern_counts = {}
for r in results:
    pattern = (r['c1'], r['c2'], r['c3'])
    if pattern not in pattern_counts:
        pattern_counts[pattern] = {'P': 0, 'C': 0, 'total': 0}
    pattern_counts[pattern]['total'] += 1
    if r['is_prime']:
        pattern_counts[pattern]['P'] += 1
    else:
        pattern_counts[pattern]['C'] += 1

print(f"  {'الگوی سینوس (p1,p2,p3)':<35} {'تعداد':<8} {'اول':<8} {'مرکب':<8} {'% اول':<8}")
print(f"  " + "-" * 70)
for pattern, counts in sorted(pattern_counts.items(), key=lambda x: -x[1]['total']):
    pct = counts['P'] / counts['total'] * 100 if counts['total'] > 0 else 0
    p_str = f"{pattern[0]}+{pattern[1]}+{pattern[2]}"
    print(f"  {p_str:<35} {counts['total']:<8} {counts['P']:<8} {counts['C']:<8} {pct:.1f}%")

# ذخیره به JSON
import json
output_path = '/home/z/my-project/download/sinus_method/three_primes_window_analysis.json'
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump({
        'total_windows': total,
        'primes_count': prime_count,
        'composites_count': composite_count,
        'prime_with_neg_sum': prime_with_neg_sum,
        'prime_with_pos_sum': prime_with_pos_sum,
        'composite_with_neg_sum': composite_with_neg_sum,
        'composite_with_pos_sum': composite_with_pos_sum,
        'pattern_counts': {f"{k[0]}+{k[1]}+{k[2]}": v for k, v in pattern_counts.items()},
        'windows': results,
    }, f, indent=2, ensure_ascii=False, default=str)
print(f"\n💾 ذخیره شد: {output_path}")
