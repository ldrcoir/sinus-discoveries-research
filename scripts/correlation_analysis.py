#!/usr/bin/env python3
"""
تحلیل همبستگی جامع (Correlation Analysis)
==========================================
همبستگی‌های بررسی‌شده:
  ۱) Pearson: مساحت، مجموع، اندازه‌ی اعداد
  ۲) Pearson: تعداد NEG در پنجره × اول بودن مجموع
  ۳) Pearson: فاصله‌های بین اعداد × مساحت
  ۴) Spearman: rank correlation
  ۵) Kendall's tau
  ۶) همبستگی ماتریسی بین چندین متغیر
  ۷) تحلیل الگوی POS+POS+POS vs اول بودن (chi-square)
"""
import sys, math, json
sys.set_int_max_str_digits(500000)
from sympy import isprime, nextprime

def get_sin_class(n):
    r = n % 12
    if r in (1, 5):  return ('POS', +0.5)
    elif r in (7, 11): return ('NEG', -0.5)
    elif r == 0:    return ('ZERO', 0.0)
    elif r == 3:    return ('UNIT', -1.0)
    elif r == 9:    return ('UNIT', +1.0)
    elif r == 2:    return ('IRR', +math.sqrt(3)/2)
    elif r == 10:   return ('IRR', -math.sqrt(3)/2)
    elif r == 4:    return ('IRR', +math.sqrt(3)/2)
    elif r == 8:    return ('IRR', -math.sqrt(3)/2)
    return ('?', 0)

# ============================================================
# توابع همبستگی
# ============================================================
def pearson_correlation(x, y):
    """همبستگی Pearson"""
    n = len(x)
    if n < 2:
        return 0
    sx = sum(x)
    sy = sum(y)
    sxx = sum(xi*xi for xi in x)
    syy = sum(yi*yi for yi in y)
    sxy = sum(xi*yi for xi, yi in zip(x, y))
    num = n*sxy - sx*sy
    den = math.sqrt((n*sxx - sx*sx) * (n*syy - sy*sy))
    if den == 0:
        return 0
    return num / den


def spearman_correlation(x, y):
    """همبستگی Spearman (rank-based)"""
    n = len(x)
    if n < 2:
        return 0
    # محاسبه‌ی رنک
    def rank(arr):
        sorted_idx = sorted(range(len(arr)), key=lambda i: arr[i])
        ranks = [0] * len(arr)
        for r, idx in enumerate(sorted_idx):
            ranks[idx] = r + 1
        return ranks
    return pearson_correlation(rank(x), rank(y))


def kendall_tau(x, y):
    """همبستگی Kendall's tau"""
    n = len(x)
    if n < 2:
        return 0
    concordant = 0
    discordant = 0
    for i in range(n):
        for j in range(i+1, n):
            if (x[i] - x[j]) * (y[i] - y[j]) > 0:
                concordant += 1
            elif (x[i] - x[j]) * (y[i] - y[j]) < 0:
                discordant += 1
    total = concordant + discordant
    if total == 0:
        return 0
    return (concordant - discordant) / total


def chi_square_test(observed):
    """آزمون chi-square برای جدول‌های contingency"""
    rows = len(observed)
    cols = len(observed[0]) if rows > 0 else 0
    
    total = sum(sum(row) for row in observed)
    if total == 0:
        return 0, 0
    
    row_sums = [sum(row) for row in observed]
    col_sums = [sum(observed[i][j] for i in range(rows)) for j in range(cols)]
    
    chi2 = 0
    for i in range(rows):
        for j in range(cols):
            expected = (row_sums[i] * col_sums[j]) / total
            if expected > 0:
                chi2 += (observed[i][j] - expected) ** 2 / expected
    
    # درجه‌ی آزادی: (rows-1) * (cols-1)
    df = (rows - 1) * (cols - 1)
    return chi2, df


# ============================================================
# تولید داده
# ============================================================
def generate_data(limit_sum, max_primes_count=20000):
    """تولید داده‌های ۳ پرایم متوالی"""
    print(f"\n⚙️  تولید پرایم‌ها...")
    primes = []
    p = 5
    while p < 200000 and len(primes) < max_primes_count:
        primes.append(p)
        p = nextprime(p)
    print(f"   تعداد پرایم: {len(primes)}")
    
    data = []
    for i in range(len(primes) - 2):
        a, b, c = primes[i], primes[i+1], primes[i+2]
        s = a + b + c
        if s > limit_sum:
            break
        
        ca, _ = get_sin_class(a)
        cb, _ = get_sin_class(b)
        cc, _ = get_sin_class(c)
        
        # مثلث و مساحت
        is_triangle = (a + b > c) and (a + c > b) and (b + c > a)
        if is_triangle:
            sp = s / 2
            area = math.sqrt(sp * (sp - a) * (sp - b) * (sp - c))
        else:
            area = 0
        
        # شمارش NEG/POS
        n_neg = sum(1 for cls in [ca, cb, cc] if cls == 'NEG')
        n_pos = sum(1 for cls in [ca, cb, cc] if cls == 'POS')
        
        # فاصله‌ها
        gap1 = b - a
        gap2 = c - b
        gap_total = c - a
        
        data.append({
            'a': a, 'b': b, 'c': c,
            'sum': s,
            'area': area,
            'floor_area': math.floor(area),
            'round_area': round(area),
            'is_prime_sum': isprime(s),
            'is_prime_floor': isprime(math.floor(area)) if area >= 2 else False,
            'is_prime_round': isprime(round(area)) if area >= 2 else False,
            'n_neg': n_neg,
            'n_pos': n_pos,
            'sin_a': ca, 'sin_b': cb, 'sin_c': cc,
            'gap1': gap1,
            'gap2': gap2,
            'gap_total': gap_total,
            'sum_mod12': s % 12,
            'a_mod12': a % 12,
            'b_mod12': b % 12,
            'c_mod12': c % 12,
        })
    
    print(f"   تعداد پنجره‌ها: {len(data)}")
    return data


# ============================================================
# تحلیل‌های همبستگی
# ============================================================
def analyze_pearson(data):
    """همبستگی Pearson بین متغیرهای عددی"""
    print("\n" + "=" * 80)
    print("📊 ۱) همبستگی Pearson بین متغیرهای عددی")
    print("=" * 80)
    
    vars_def = [
        ('a (ضلع ۱)', [d['a'] for d in data]),
        ('b (ضلع ۲)', [d['b'] for d in data]),
        ('c (ضلع ۳)', [d['c'] for d in data]),
        ('sum (مجموع)', [d['sum'] for d in data]),
        ('area (مساحت)', [d['area'] for d in data]),
        ('floor_area', [d['floor_area'] for d in data]),
        ('round_area', [d['round_area'] for d in data]),
        ('is_prime_sum (۰/۱)', [1 if d['is_prime_sum'] else 0 for d in data]),
        ('is_prime_floor (۰/۱)', [1 if d['is_prime_floor'] else 0 for d in data]),
        ('n_neg', [d['n_neg'] for d in data]),
        ('n_pos', [d['n_pos'] for d in data]),
        ('gap1', [d['gap1'] for d in data]),
        ('gap2', [d['gap2'] for d in data]),
        ('gap_total', [d['gap_total'] for d in data]),
    ]
    
    # ماتریس همبستگی
    n = len(vars_def)
    print(f"\nماتریس همبستگی Pearson (قسمت بالا مثلثی):")
    print(f"\n  ", end='')
    for j in range(n):
        print(f"{vars_def[j][0][:10]:<12}", end='')
    print()
    
    correlations = {}
    for i in range(n):
        print(f"{vars_def[i][0][:10]:<12}", end='')
        for j in range(n):
            if i == j:
                print(f"{'۱.۰۰':<12}", end='')
            elif j > i:
                r = pearson_correlation(vars_def[i][1], vars_def[j][1])
                print(f"{r:+.3f}".ljust(12), end='')
                correlations[(vars_def[i][0], vars_def[j][0])] = r
            else:
                print(f"{'·':<12}", end='')
        print()
    
    return correlations


def analyze_spearman(data):
    """همبستگی Spearman"""
    print("\n" + "=" * 80)
    print("📊 ۲) همبستگی Spearman (برای روابط غیرخطی)")
    print("=" * 80)
    
    pairs = [
        ('sum', 'area', [d['sum'] for d in data], [d['area'] for d in data]),
        ('n_neg', 'is_prime_sum', [d['n_neg'] for d in data], [1 if d['is_prime_sum'] else 0 for d in data]),
        ('gap_total', 'area', [d['gap_total'] for d in data], [d['area'] for d in data]),
        ('floor_area', 'is_prime_floor', [d['floor_area'] for d in data], [1 if d['is_prime_floor'] else 0 for d in data]),
        ('round_area', 'is_prime_round', [d['round_area'] for d in data], [1 if d['is_prime_round'] else 0 for d in data]),
    ]
    
    print(f"\n  {'متغیر ۱':<20} {'متغیر ۲':<20} {'Pearson':<12} {'Spearman':<12} {'Kendall':<12}")
    print(f"  {'-'*75}")
    
    for x_label, y_label, x, y in pairs:
        r_p = pearson_correlation(x, y)
        r_s = spearman_correlation(x, y)
        r_k = kendall_tau(x, y)
        print(f"  {x_label:<20} {y_label:<20} {r_p:+.4f}".ljust(50), f"{r_s:+.4f}".ljust(20), f"{r_k:+.4f}")


def analyze_pattern_correlation(data):
    """همبستگی الگو با اول بودن"""
    print("\n" + "=" * 80)
    print("📊 ۳) الگوی سینوس × اول بودن (chi-square)")
    print("=" * 80)
    
    # جدول contingency: الگو × اول/مرکب
    pattern_prime = {}
    for d in data:
        pattern = (d['sin_a'], d['sin_b'], d['sin_c'])
        if pattern not in pattern_prime:
            pattern_prime[pattern] = {'P': 0, 'C': 0}
        if d['is_prime_sum']:
            pattern_prime[pattern]['P'] += 1
        else:
            pattern_prime[pattern]['C'] += 1
    
    print(f"\n  {'الگو':<25} {'اول (P)':<10} {'مرکب (C)':<10} {'جمع':<8} {'% اول':<10}")
    print(f"  {'-'*70}")
    
    sorted_patterns = sorted(pattern_prime.items(), key=lambda x: -(x[1]['P'] / x[1]['total'] if x[1]['total'] > 0 else 0) if isinstance(x[1].get('total'), int) else 0)
    
    # مرتب‌سازی بر اساس تعداد کل
    sorted_patterns = sorted(pattern_prime.items(), key=lambda x: -(x[1]['P'] + x[1]['C']))
    
    observed = []
    for pattern, counts in sorted_patterns:
        total = counts['P'] + counts['C']
        pct = counts['P'] / total * 100 if total > 0 else 0
        p_str = "+".join(pattern)
        print(f"  {p_str:<25} {counts['P']:<10} {counts['C']:<10} {total:<8} {pct:.1f}%")
        observed.append([counts['P'], counts['C']])
    
    chi2, df = chi_square_test(observed)
    print(f"\n  آماره‌ی chi-square: {chi2:.2f}")
    print(f"  درجه‌ی آزادی: {df}")
    print(f"  (اگه chi² > ۱۵ برای df=۷، معنی‌دار است)")


def analyze_neg_count_correlation(data):
    """همبستگی تعداد NEG با اول بودن"""
    print("\n" + "=" * 80)
    print("📊 ۴) تعداد NEG در پنجره × اول بودن مجموع")
    print("=" * 80)
    
    neg_count_prime = {0: {'P': 0, 'C': 0}, 1: {'P': 0, 'C': 0}, 2: {'P': 0, 'C': 0}, 3: {'P': 0, 'C': 0}}
    for d in data:
        if d['is_prime_sum']:
            neg_count_prime[d['n_neg']]['P'] += 1
        else:
            neg_count_prime[d['n_neg']]['C'] += 1
    
    print(f"\n  {'تعداد NEG':<12} {'اول (P)':<10} {'مرکب (C)':<10} {'جمع':<8} {'% اول':<10}")
    print(f"  {'-'*50}")
    for n_neg, counts in neg_count_prime.items():
        total = counts['P'] + counts['C']
        if total > 0:
            pct = counts['P'] / total * 100
            print(f"  {n_neg:<12} {counts['P']:<10} {counts['C']:<10} {total:<8} {pct:.1f}%")
    
    # محاسبه‌ی همبستگی نقطه‌ای
    n_neg_list = [d['n_neg'] for d in data]
    is_prime_list = [1 if d['is_prime_sum'] else 0 for d in data]
    r = pearson_correlation(n_neg_list, is_prime_list)
    print(f"\n  همبستگی Pearson بین تعداد NEG و اول بودن: {r:+.4f}")
    
    r_s = spearman_correlation(n_neg_list, is_prime_list)
    print(f"  همبستگی Spearman: {r_s:+.4f}")


def analyze_mod12_correlation(data):
    """همبستگی mod 12 با اول بودن"""
    print("\n" + "=" * 80)
    print("📊 ۵) sum mod 12 × اول بودن")
    print("=" * 80)
    
    mod12_prime = {}
    for d in data:
        r = d['sum_mod12']
        if r not in mod12_prime:
            mod12_prime[r] = {'P': 0, 'C': 0}
        if d['is_prime_sum']:
            mod12_prime[r]['P'] += 1
        else:
            mod12_prime[r]['C'] += 1
    
    print(f"\n  {'sum mod 12':<12} {'اول':<8} {'مرکب':<8} {'جمع':<8} {'% اول':<10} {'کلاس':<10}")
    print(f"  {'-'*55}")
    for r in sorted(mod12_prime.keys()):
        counts = mod12_prime[r]
        total = counts['P'] + counts['C']
        pct = counts['P'] / total * 100 if total > 0 else 0
        if r in (1, 5):
            cls = 'POS'
        elif r in (7, 11):
            cls = 'NEG'
        else:
            cls = 'دیگر'
        print(f"  {r:<12} {counts['P']:<8} {counts['C']:<8} {total:<8} {pct:.1f}%      {cls}")


def analyze_area_size_correlation(data):
    """همبستگی بین اندازه‌ی مساحت و اول بودن مساحت رند"""
    print("\n" + "=" * 80)
    print("📊 ۶) اندازه‌ی مساحت × اول بودن (تأثیر اندازه)")
    print("=" * 80)
    
    # دسته‌بندی بر اساس اندازه‌ی مساحت
    ranges = [
        (0, 100, '< 100'),
        (100, 1000, '100-999'),
        (1000, 10000, '1K-10K'),
        (10000, 100000, '10K-100K'),
        (100000, 1000000, '100K-1M'),
        (1000000, float('inf'), '> 1M'),
    ]
    
    print(f"\n  {'بازه‌ی مساحت':<15} {'اول (floor)':<12} {'مرکب (floor)':<13} {'اول (round)':<12} {'مرکب (round)':<13}")
    print(f"  {'-'*65}")
    
    for low, high, label in ranges:
        subset = [d for d in data if low <= d['area'] < high]
        if not subset:
            continue
        p_floor = sum(1 for d in subset if d['is_prime_floor'])
        c_floor = sum(1 for d in subset if not d['is_prime_floor'] and d['floor_area'] >= 2)
        p_round = sum(1 for d in subset if d['is_prime_round'])
        c_round = sum(1 for d in subset if not d['is_prime_round'] and d['round_area'] >= 2)
        total = len(subset)
        print(f"  {label:<15} {p_floor:<12} {c_floor:<13} {p_round:<12} {c_round:<13} (n={total})")
    
    # همبستگی بین مساحت و «اول بودن مساحت رند»
    area_list = [d['area'] for d in data]
    is_prime_round_list = [1 if d['is_prime_round'] else 0 for d in data]
    
    r = pearson_correlation(area_list, is_prime_round_list)
    r_s = spearman_correlation(area_list, is_prime_round_list)
    print(f"\n  همبستگی Pearson بین اندازه‌ی مساحت و اول بودن مساحت رند: {r:+.4f}")
    print(f"  همبستگی Spearman: {r_s:+.4f}")
    
    # همبستگی با log(area)
    log_area = [math.log(d['area']) if d['area'] > 0 else 0 for d in data]
    r_log = pearson_correlation(log_area, is_prime_round_list)
    print(f"  همبستگی Pearson بین log(مساحت) و اول بودن: {r_log:+.4f}")


def analyze_gap_correlation(data):
    """همبستگی فاصله‌ها با مساحت و اول بودن"""
    print("\n" + "=" * 80)
    print("📊 ۷) همبستگی فاصله‌های بین اعداد اول با مساحت/اول بودن")
    print("=" * 80)
    
    pairs = [
        ('gap1 (b-a)', 'area', [d['gap1'] for d in data], [d['area'] for d in data]),
        ('gap2 (c-b)', 'area', [d['gap2'] for d in data], [d['area'] for d in data]),
        ('gap_total (c-a)', 'area', [d['gap_total'] for d in data], [d['area'] for d in data]),
        ('gap1', 'is_prime_sum', [d['gap1'] for d in data], [1 if d['is_prime_sum'] else 0 for d in data]),
        ('gap2', 'is_prime_sum', [d['gap2'] for d in data], [1 if d['is_prime_sum'] else 0 for d in data]),
        ('gap_total', 'is_prime_sum', [d['gap_total'] for d in data], [1 if d['is_prime_sum'] else 0 for d in data]),
        ('gap1', 'floor_area', [d['gap1'] for d in data], [d['floor_area'] for d in data]),
        ('gap2', 'floor_area', [d['gap2'] for d in data], [d['floor_area'] for d in data]),
        ('gap1+gap2', 'is_prime_sum', [d['gap1'] + d['gap2'] for d in data], [1 if d['is_prime_sum'] else 0 for d in data]),
    ]
    
    print(f"\n  {'متغیر ۱':<20} {'متغیر ۲':<20} {'Pearson':<12} {'Spearman':<12} {'Kendall':<12}")
    print(f"  {'-'*75}")
    for x_label, y_label, x, y in pairs:
        r_p = pearson_correlation(x, y)
        r_s = spearman_correlation(x, y)
        r_k = kendall_tau(x, y)
        print(f"  {x_label:<20} {y_label:<20} {r_p:+.4f}".ljust(50), f"{r_s:+.4f}".ljust(20), f"{r_k:+.4f}")


def main():
    print("=" * 80)
    print("🚀 تحلیل همبستگی جامع — Correlation Analysis")
    print("=" * 80)
    
    # تولید داده‌ها
    data = generate_data(limit_sum=10000)
    
    # ۱) Pearson
    correlations = analyze_pearson(data)
    
    # ۲) Spearman / Kendall
    analyze_spearman(data)
    
    # ۳) الگوی سینوس
    analyze_pattern_correlation(data)
    
    # ۴) تعداد NEG
    analyze_neg_count_correlation(data)
    
    # ۵) mod 12
    analyze_mod12_correlation(data)
    
    # ۶) اندازه‌ی مساحت
    analyze_area_size_correlation(data)
    
    # ۷) فاصله‌ها
    analyze_gap_correlation(data)
    
    # ذخیره
    print("\n" + "=" * 80)
    print("💾 ذخیره نتایج ...")
    print("=" * 80)
    
    output = {
        'meta': {
            'generated_at': '2026-10-26',
            'description': 'تحلیل همبستگی جامع',
            'sample_count': len(data),
        },
        'pearson_correlations': {f"{k[0]} × {k[1]}": v for k, v in correlations.items()},
        'data': data,
    }
    
    output_path = '/home/z/my-project/download/sinus_method/correlation_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path}")
    
    print("\n" + "=" * 80)
    print("✅ تحلیل همبستگی کامل شد!")
    print("=" * 80)


if __name__ == '__main__':
    main()
