#!/usr/bin/env python3
"""
آزمایش: سه عدد اول متوالی به‌عنوان اضلاع مثلث
==================================================
نکات:
  ۱) مثلث نامساوی اکید: a + b > c (نه >=)
  ۲) مساحت با فرمول هرون:
       s = (a+b+c)/2  (نیم محیط)
       S = sqrt(s(s-a)(s-b)(s-c))
  ۳) تحلیل الگوی سینوس:
     - اگه رقم اول و دوم مثبت (POS) باشند
     - چند مورد اول / چند مورد مرکب؟
  ۴) پنجره را بازتر می‌کنیم - اعداد تا LIMIT بزرگ‌تر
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

# محدودیت: مجموع > LIMIT کل پنجره‌ها
LIMIT = 5000

# تولید پرایم‌ها
primes = []
p = 5
while p < 20000:
    primes.append(p)
    p = nextprime(p)

print("=" * 130)
print(f"📐 آزمایش: سه عدد اول متوالی به‌عنوان اضلاع مثلث (تا مجموع {LIMIT})")
print("=" * 130)
print()
print("فرمول مساحت (هرون): S = √[s(s-a)(s-b)(s-c)]  که  s = (a+b+c)/2")
print("نابرابری مثلثی (اکید):  a + b > c  برای همه‌ی جفت‌ها")
print()

print(f"{'#':<4} {'a':<6}{'b':<6}{'c':<6} {'sin_a':<7}{'sin_b':<7}{'sin_c':<7} {'مثلث':<6} {'sum':<7} {'نوع':<5} {'مساحت':<12} {'sum%12':<7} {'sin(30·sum°)':<14} {'عوامل/یادداشت'}")
print("-" * 130)

results = []
prime_count = 0
composite_count = 0
no_triangle_count = 0
# تحلیل الگوی «اول و دوم مثبت» (POS+POS+...)
first_second_pos_count = 0
first_second_pos_prime = 0
first_second_pos_composite = 0
first_second_pos_no_triangle = 0

for i in range(len(primes) - 2):
    a, b, c = primes[i], primes[i+1], primes[i+2]
    s_sum = a + b + c
    
    if s_sum > LIMIT:
        break
    
    # کلاس سینوس هر ضلع
    ca, sa_val, ma = get_sin_class(a)
    cb, sb_val, mb = get_sin_class(b)
    cc, sc_val, mc = get_sin_class(c)
    
    # بررسی مثلثی بودن
    is_triangle = (a + b > c) and (a + c > b) and (b + c > a)
    triangle_str = "✅" if is_triangle else "❌"
    
    # محاسبه‌ی مساحت اگه مثلث باشد
    if is_triangle:
        sp = (a + b + c) / 2
        try:
            area = math.sqrt(sp * (sp - a) * (sp - b) * (sp - c))
            area_str = f"{area:.3f}"
        except:
            area_str = "خطا"
    else:
        area_str = "—"
    
    # اول یا مرکب بودن مجموع
    is_p = isprime(s_sum)
    type_str = "✅P" if is_p else "❌C"
    
    if is_p:
        prime_count += 1
    else:
        composite_count += 1
    
    if not is_triangle:
        no_triangle_count += 1
    
    # تحلیل: اول و دوم مثبت
    if ca == 'POS' and cb == 'POS':
        first_second_pos_count += 1
        if not is_triangle:
            first_second_pos_no_triangle += 1
        elif is_p:
            first_second_pos_prime += 1
        else:
            first_second_pos_composite += 1
    
    # کلاس سینوس مجموع
    cs, ss_val, ms = get_sin_class(s_sum)
    
    # عوامل
    if not is_p:
        factors = factorint(s_sum)
        factor_list = []
        for f, e in factors.items():
            factor_list.append(f"{f}^{e}" if e > 1 else str(f))
        factors_str = " × ".join(factor_list)
    else:
        factors_str = f"{s_sum} (اول)"
    
    # اگه مثلث نبود، یادداشت اضافه کن
    if not is_triangle:
        if factors_str == f"{s_sum} (اول)":
            factors_str = "مثلث نمی‌سازد"
        else:
            factors_str += " (مثلث نمی‌سازد)"
    
    # ذخیره
    results.append({
        'i': i+1,
        'a': a, 'b': b, 'c': c,
        'sin_a': ca, 'sin_b': cb, 'sin_c': cc,
        'is_triangle': is_triangle,
        'sum': s_sum,
        'is_prime': is_p,
        'area': area_str,
        'sum_class': cs,
        'sum_mod12': ms,
        'factors': factors_str,
    })
    
    print(f"{i+1:<4} {a:<6}{b:<6}{c:<6} {ca:<7}{cb:<7}{cc:<7} {triangle_str:<6} {s_sum:<7} {type_str:<5} {area_str:<12} {ms:<7} {cs+'('+('+' if ss_val>=0 else '-')+str(abs(ss_val))+')':<14} {factors_str}")

# خلاصه
print()
print("=" * 130)
print("📊 خلاصه")
print("=" * 130)
total = prime_count + composite_count
print(f"کل پنجره‌ها: {total}")
print(f"  ✅ اول:   {prime_count} ({prime_count/total*100:.1f}%)")
print(f"  ❌ مرکب: {composite_count} ({composite_count/total*100:.1f}%)")
print(f"  ⚠️ مثلث نمی‌سازد: {no_triangle_count}")

print()
print("=" * 130)
print("🔍 تحلیل: وقتی رقم اول و دوم (POS, POS) مثبت باشند")
print("=" * 130)
print(f"کل موارد با POS+POS: {first_second_pos_count}")
print(f"  ✅ مثلث + اول:   {first_second_pos_prime}")
print(f"  ❌ مثلث + مرکب: {first_second_pos_composite}")
print(f"  ⚠️ مثلث نمی‌سازد: {first_second_pos_no_triangle}")

if first_second_pos_prime + first_second_pos_composite > 0:
    ratio = first_second_pos_prime / (first_second_pos_prime + first_second_pos_composite) * 100
    print(f"  → نسبت اول به کل مثلث‌سازنده: {ratio:.1f}%")

# الگوی کامل سینوس
print()
print("=" * 130)
print("🌊 الگوی سینوس (a,b,c) × «مثلث/غیر/نوع»")
print("=" * 130)
pattern_counts = {}
for r in results:
    pattern = (r['sin_a'], r['sin_b'], r['sin_c'])
    if pattern not in pattern_counts:
        pattern_counts[pattern] = {'P': 0, 'C': 0, 'no_tri': 0, 'total': 0}
    pattern_counts[pattern]['total'] += 1
    if not r['is_triangle']:
        pattern_counts[pattern]['no_tri'] += 1
    elif r['is_prime']:
        pattern_counts[pattern]['P'] += 1
    else:
        pattern_counts[pattern]['C'] += 1

print(f"  {'الگوی سینوس (a,b,c)':<25} {'کل':<6} {'مثلث':<8} {'اول':<8} {'مرکب':<8} {'بدون مثلث':<10} {'% اول':<8}")
print(f"  " + "-" * 85)
for pattern, counts in sorted(pattern_counts.items(), key=lambda x: -x[1]['total']):
    p_str = f"{pattern[0]}+{pattern[1]}+{pattern[2]}"
    triangle_total = counts['P'] + counts['C']
    pct = counts['P'] / triangle_total * 100 if triangle_total > 0 else 0
    print(f"  {p_str:<25} {counts['total']:<6} {triangle_total:<8} {counts['P']:<8} {counts['C']:<8} {counts['no_tri']:<10} {pct:.1f}%")

# ذخیره
output_path = '/home/z/my-project/download/sinus_method/triangle_three_primes_analysis.json'
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump({
        'total_windows': total,
        'prime_count': prime_count,
        'composite_count': composite_count,
        'no_triangle_count': no_triangle_count,
        'first_second_pos': {
            'total': first_second_pos_count,
            'prime': first_second_pos_prime,
            'composite': first_second_pos_composite,
            'no_triangle': first_second_pos_no_triangle,
        },
        'pattern_counts': {f"{k[0]}+{k[1]}+{k[2]}": v for k, v in pattern_counts.items()},
        'windows': results,
    }, f, indent=2, ensure_ascii=False, default=str)
print(f"\n💾 ذخیره شد: {output_path}")
