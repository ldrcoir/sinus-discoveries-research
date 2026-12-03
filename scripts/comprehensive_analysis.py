#!/usr/bin/env python3
"""
تحلیل جامع: مساحت‌ها، قسمت صحیح، رند شدن، و گسترش پنجره
==========================================================
۱) مساحت‌ها — قسمت صحیح را بگیر و تحلیل کن
۲) مساحت‌ها را رند کن (round to int) و تحلیل کن
۳) پنجره را تا 100000 باز کن
۴) ۴ و ۵ عدد اول هم امتحان کن
"""
import sys, math, json
sys.set_int_max_str_digits(500000)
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


def analyze_window(primes_window, label="3 primes"):
    """تحلیل یک پنجره با اعداد اول"""
    a = primes_window[0]
    b = primes_window[1]
    c = primes_window[2]
    s_sum = a + b + c
    
    # کلاس سینوس هر ضلع
    ca, _, _ = get_sin_class(a)
    cb, _, _ = get_sin_class(b)
    cc, _, _ = get_sin_class(c)
    
    # مثلثی بودن
    is_triangle = (a + b > c) and (a + c > b) and (b + c > a)
    
    if is_triangle:
        sp = (a + b + c) / 2
        try:
            area = math.sqrt(sp * (sp - a) * (sp - b) * (sp - c))
        except:
            area = 0.0
    else:
        area = 0.0
    
    is_p = isprime(s_sum)
    
    return {
        'a': a, 'b': b, 'c': c,
        'sin_a': ca, 'sin_b': cb, 'sin_c': cc,
        'is_triangle': is_triangle,
        'sum': s_sum,
        'is_prime': is_p,
        'area': area,
        'floor_area': math.floor(area) if is_triangle else 0,
        'round_area': round(area) if is_triangle else 0,
    }


def analyze_set(primes_list, window_size, limit_sum):
    """تحلیل مجموعه‌ای از پنجره‌ها"""
    results = []
    for i in range(len(primes_list) - window_size + 1):
        window = primes_list[i:i+window_size]
        s = sum(window)
        if s > limit_sum:
            break
        
        if window_size == 3:
            r = analyze_window(window, label=f"3 primes")
            r['pattern'] = (r['sin_a'], r['sin_b'], r['sin_c'])
        elif window_size == 4:
            # ۴ ضلع: سه‌گوشه مساحت نمی‌سازد ولی «چارضلعی» می‌سازد — مساحت با فرمول Brahmagupta
            a, b, c, d = window
            sp = (a + b + c + d) / 2
            try:
                # مساحت ماکزیمم چارضلعی محاطی ( cyclic quadrilateral)
                area = math.sqrt(max(0, (sp-a)*(sp-b)*(sp-c)*(sp-d)))
            except:
                area = 0.0
            cs = [get_sin_class(x)[0] for x in window]
            r = {
                'a': a, 'b': b, 'c': c, 'd': d,
                'sin_a': cs[0], 'sin_b': cs[1], 'sin_c': cs[2], 'sin_d': cs[3],
                'is_triangle': True,  # برای چارضلعی
                'sum': s,
                'is_prime': isprime(s),
                'area': area,
                'floor_area': math.floor(area),
                'round_area': round(area),
                'pattern': tuple(cs),
            }
        elif window_size == 5:
            # ۵ عدد اول — مساحت با تقریب (مثلاً فرمول n-gon)
            # برای سادگی: مساحت تقریبی با فرض چندضلعی منتظم
            # مساحت = (n/4) * cot(π/n) * s²
            # ولی این اضلاع مختلف هستند. بگذار مساحت بر اساس جمع اضلاع باشد
            n = 5
            avg_side = s / n
            # مساحت چندضلعی منتظم با ضلع avg_side
            area = (n / 4) * (1 / math.tan(math.pi / n)) * (avg_side ** 2)
            cs = [get_sin_class(x)[0] for x in window]
            r = {
                'window': window,
                'pattern': tuple(cs),
                'sum': s,
                'is_prime': isprime(s),
                'area': area,
                'floor_area': math.floor(area),
                'round_area': round(area),
                'is_triangle': True,
            }
        
        results.append(r)
    
    return results


def analyze_floor_and_round_areas(results, label):
    """تحلیل قسمت صحیح و رند مساحت‌ها"""
    print(f"\n{'='*80}")
    print(f"📊 تحلیل مساحت — {label}")
    print(f"{'='*80}")
    
    if not results:
        print("بدون داده.")
        return
    
    # فقط مواردی که مثلث می‌سازند
    valid = [r for r in results if r.get('is_triangle', True) and r['area'] > 0]
    
    print(f"\nتعداد پنجره‌های معتبر (مثلث‌سازنده): {len(valid)}")
    
    # ۱) خود مساحت اعشاری
    floor_prime = sum(1 for r in valid if isprime(r['floor_area']) and r['floor_area'] >= 2)
    floor_composite = sum(1 for r in valid if r['floor_area'] >= 2 and not isprime(r['floor_area']))
    floor_zero_one = sum(1 for r in valid if r['floor_area'] < 2)
    
    print(f"\n۱) قسمت صحیح مساحت (floor):")
    print(f"   ✅ اول:     {floor_prime}")
    print(f"   ❌ مرکب:    {floor_composite}")
    print(f"   🟦 0 یا 1:  {floor_zero_one}")
    if floor_prime + floor_composite > 0:
        print(f"   نسبت اول: {floor_prime/(floor_prime+floor_composite)*100:.1f}%")
    
    # ۲) مساحت رند شده
    round_prime = sum(1 for r in valid if isprime(r['round_area']) and r['round_area'] >= 2)
    round_composite = sum(1 for r in valid if r['round_area'] >= 2 and not isprime(r['round_area']))
    round_zero_one = sum(1 for r in valid if r['round_area'] < 2)
    
    print(f"\n۲) مساحت رند شده (round):")
    print(f"   ✅ اول:     {round_prime}")
    print(f"   ❌ مرکب:    {round_composite}")
    print(f"   🟦 0 یا 1:  {round_zero_one}")
    if round_prime + round_composite > 0:
        print(f"   نسبت اول: {round_prime/(round_prime+round_composite)*100:.1f}%")
    
    # ۳) خود مساحت (اعشاری) — آیا عدد صحیح است؟
    int_area_count = sum(1 for r in valid if r['area'] == math.floor(r['area']))
    print(f"\n۳) خود مساحت اعشاری — تعداد مواردی که مساحت عدد صحیح است: {int_area_count}")
    
    # نمونه‌های مساحت صحیح
    int_examples = [(r['a'], r['b'], r['c'], int(r['area'])) for r in valid if r['area'] == math.floor(r['area']) and r['area'] > 0][:10]
    if int_examples:
        print(f"   نمونه‌ها (a, b, c, area): {int_examples}")
    
    # ۴) توزیع مساحت‌ها
    if valid:
        areas = [r['area'] for r in valid]
        print(f"\n۴) توزیع مساحت‌ها:")
        print(f"   کوچک‌ترین: {min(areas):.3f}")
        print(f"   بزرگ‌ترین: {max(areas):.3f}")
        print(f"   میانگین:  {sum(areas)/len(areas):.3f}")
    
    # ۵) مقایسه
    print(f"\n۵) مقایسه‌ی نسبت اول‌ها:")
    print(f"   {'شاخص':<25} {'اول':<8} {'مرکب':<8} {'نسبت':<10}")
    print(f"   {'-'*55}")
    print(f"   {'مجموع خود اعداد':<25} {sum(1 for r in valid if r['is_prime']):<8} {sum(1 for r in valid if not r['is_prime']):<8} {sum(1 for r in valid if r['is_prime'])/len(valid)*100:.1f}%")
    if floor_prime + floor_composite > 0:
        print(f"   {'قسمت صحیح مساحت':<25} {floor_prime:<8} {floor_composite:<8} {floor_prime/(floor_prime+floor_composite)*100:.1f}%")
    if round_prime + round_composite > 0:
        print(f"   {'مساحت رند شده':<25} {round_prime:<8} {round_composite:<8} {round_prime/(round_prime+round_composite)*100:.1f}%")


def analyze_patterns(results, label):
    """تحلیل الگوی سینوس"""
    print(f"\n{'='*80}")
    print(f"🌊 الگوی سینوس — {label}")
    print(f"{'='*80}")
    
    pattern_counts = {}
    for r in results:
        pattern = r['pattern']
        if pattern not in pattern_counts:
            pattern_counts[pattern] = {'P': 0, 'C': 0, 'total': 0}
        pattern_counts[pattern]['total'] += 1
        if r['is_prime']:
            pattern_counts[pattern]['P'] += 1
        else:
            pattern_counts[pattern]['C'] += 1
    
    print(f"\n  {'الگو':<35} {'کل':<6} {'اول':<8} {'مرکب':<8} {'% اول':<10}")
    print(f"  {'-'*70}")
    for pattern, counts in sorted(pattern_counts.items(), key=lambda x: -x[1]['total']):
        pct = counts['P'] / counts['total'] * 100 if counts['total'] > 0 else 0
        p_str = "+".join(pattern)
        print(f"  {p_str:<35} {counts['total']:<6} {counts['P']:<8} {counts['C']:<8} {pct:.1f}%")


def main():
    print("=" * 80)
    print("🚀 تحلیل جامع — مساحت‌ها، رند، الگو، و گسترش پنجره")
    print("=" * 80)
    
    # تولید همه‌ی پرایم‌ها تا 200000 (فضای کافی)
    print("\n⚙️  تولید پرایم‌ها ...")
    primes = []
    p = 5
    while p < 200000:
        primes.append(p)
        p = nextprime(p)
    print(f"   تعداد پرایم‌ها: {len(primes)}")
    
    # ===================
    # بخش ۱: ۳ عدد اول — تا مجموع ۵۰۰۰
    # ===================
    print("\n" + "🔥" * 40)
    print("بخش ۱: ۳ عدد اول متوالی تا مجموع ۵۰۰۰ (پنجره‌ی اصلی)")
    print("🔥" * 40)
    
    results_3_5k = analyze_set(primes, 3, 5000)
    print(f"\nتعداد پنجره‌ها: {len(results_3_5k)}")
    analyze_floor_and_round_areas(results_3_5k, "۳ پرایم، تا ۵۰۰۰")
    analyze_patterns(results_3_5k, "۳ پرایم، تا ۵۰۰۰")
    
    # ===================
    # بخش ۲: ۳ عدد اول — تا مجموع ۱۰۰۰۰۰ (گسترش)
    # ===================
    print("\n" + "🚀" * 40)
    print("بخش ۲: ۳ عدد اول متوالی تا مجموع ۱۰۰۰۰۰ (گسترش یافته)")
    print("🚀" * 40)
    
    results_3_100k = analyze_set(primes, 3, 100000)
    print(f"\nتعداد پنجره‌ها: {len(results_3_100k)}")
    analyze_floor_and_round_areas(results_3_100k, "۳ پرایم، تا ۱۰۰K")
    analyze_patterns(results_3_100k, "۳ پرایم، تا ۱۰۰K")
    
    # ===================
    # بخش ۳: ۴ عدد اول
    # ===================
    print("\n" + "💎" * 40)
    print("بخش ۳: ۴ عدد اول متوالی (چارضلعی) تا مجموع ۵۰۰۰")
    print("💎" * 40)
    
    results_4 = analyze_set(primes, 4, 5000)
    print(f"\nتعداد پنجره‌ها: {len(results_4)}")
    analyze_floor_and_round_areas(results_4, "۴ پرایم، تا ۵۰۰۰")
    analyze_patterns(results_4, "۴ پرایم، تا ۵۰۰۰")
    
    # ===================
    # بخش ۴: ۵ عدد اول
    # ===================
    print("\n" + "🌟" * 40)
    print("بخش ۴: ۵ عدد اول متوالی (چندضلعی) تا مجموع ۵۰۰۰")
    print("🌟" * 40)
    
    results_5 = analyze_set(primes, 5, 5000)
    print(f"\nتعداد پنجره‌ها: {len(results_5)}")
    analyze_floor_and_round_areas(results_5, "۵ پرایم، تا ۵۰۰۰")
    analyze_patterns(results_5, "۵ پرایم، تا ۵۰۰۰")
    
    # ذخیره نتایج
    print("\n" + "=" * 80)
    print("💾 ذخیره نتایج ...")
    print("=" * 80)
    
    output = {
        'meta': {
            'generated_at': '2026-10-26',
            'description': 'تحلیل جامع: مساحت، رند، الگو، گسترش پنجره',
        },
        'three_primes_to_5k': {
            'count': len(results_3_5k),
            'windows': results_3_5k,
        },
        'three_primes_to_100k': {
            'count': len(results_3_100k),
            'windows': results_3_100k,
        },
        'four_primes_to_5k': {
            'count': len(results_4),
            'windows': results_4,
        },
        'five_primes_to_5k': {
            'count': len(results_5),
            'windows': results_5,
        },
    }
    
    output_path = '/home/z/my-project/download/sinus_method/comprehensive_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path}")
    print(f"   حجم: {os.path.getsize(output_path):,} bytes")
    
    # ===================
    # جمع‌بندی نهایی
    # ===================
    print("\n" + "=" * 80)
    print("📋 جمع‌بندی نهایی")
    print("=" * 80)
    
    def quick_stats(results, label):
        valid = [r for r in results if r.get('area', 0) > 0]
        if not valid:
            return
        
        sum_prime = sum(1 for r in valid if r['is_prime'])
        sum_total = len(valid)
        
        floor_p = sum(1 for r in valid if r['floor_area'] >= 2 and isprime(r['floor_area']))
        floor_total = sum(1 for r in valid if r['floor_area'] >= 2)
        
        round_p = sum(1 for r in valid if r['round_area'] >= 2 and isprime(r['round_area']))
        round_total = sum(1 for r in valid if r['round_area'] >= 2)
        
        print(f"\n{label}:")
        print(f"  مجموع خود اعداد:   {sum_prime}/{sum_total} = {sum_prime/sum_total*100:.1f}%")
        if floor_total > 0:
            print(f"  قسمت صحیح مساحت:  {floor_p}/{floor_total} = {floor_p/floor_total*100:.1f}%")
        if round_total > 0:
            print(f"  مساحت رند شده:    {round_p}/{round_total} = {round_p/round_total*100:.1f}%")
    
    quick_stats(results_3_5k, "۳ پرایم تا ۵۰۰۰")
    quick_stats(results_3_100k, "۳ پرایم تا ۱۰۰K")
    quick_stats(results_4, "۴ پرایم تا ۵۰۰۰")
    quick_stats(results_5, "۵ پرایم تا ۵۰۰۰")


import os
if __name__ == '__main__':
    main()
