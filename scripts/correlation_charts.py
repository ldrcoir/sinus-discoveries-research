#!/usr/bin/env python3
"""
رسم نمودارهای همبستگی
"""
import sys, math, json
sys.set_int_max_str_digits(500000)
from sympy import isprime, nextprime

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
    r = n % 12
    if r in (1, 5):  return ('POS', +0.5)
    elif r in (7, 11): return ('NEG', -0.5)
    return ('OTHER', 0)

# تولید داده‌ها
print("⚙️  تولید داده...")
primes = []
p = 5
while p < 200000:
    primes.append(p)
    p = nextprime(p)
print(f"   تعداد پرایم: {len(primes)}")

data = []
for i in range(len(primes) - 2):
    a, b, c = primes[i], primes[i+1], primes[i+2]
    s = a + b + c
    if s > 10000:
        break
    
    ca, _ = get_sin_class(a)
    cb, _ = get_sin_class(b)
    cc, _ = get_sin_class(c)
    
    is_triangle = (a + b > c) and (a + c > b) and (b + c > a)
    if is_triangle:
        sp = s / 2
        area = math.sqrt(sp * (sp - a) * (sp - b) * (sp - c))
    else:
        area = 0
    
    n_neg = sum(1 for cls in [ca, cb, cc] if cls == 'NEG')
    n_pos = sum(1 for cls in [ca, cb, cc] if cls == 'POS')
    
    data.append({
        'a': a, 'b': b, 'c': c, 'sum': s,
        'area': area,
        'floor_area': math.floor(area),
        'round_area': round(area),
        'is_prime_sum': isprime(s),
        'is_prime_floor': isprime(math.floor(area)) if area >= 2 else False,
        'is_prime_round': isprime(round(area)) if area >= 2 else False,
        'n_neg': n_neg, 'n_pos': n_pos,
        'sin_a': ca, 'sin_b': cb, 'sin_c': cc,
        'gap1': b - a, 'gap2': c - b, 'gap_total': c - a,
        'sum_mod12': s % 12,
    })

print(f"   تعداد پنجره: {len(data)}")

# رسم نمودارها
fig, axes = plt.subplots(3, 2, figsize=(14, 16), constrained_layout=True)
fig.suptitle('تحلیل همبستگی — سه عدد اول متوالی به‌عنوان اضلاع مثلث', fontsize=16, fontweight='bold')

# ۱) Scatter: sum vs area
sums = [d['sum'] for d in data]
areas = [d['area'] for d in data]
colors = ['green' if d['is_prime_sum'] else 'red' for d in data]
ax = axes[0, 0]
ax.scatter(sums, areas, c=colors, alpha=0.6, s=20)
ax.set_xlabel('مجموع (sum)')
ax.set_ylabel('مساحت')
ax.set_title('۱) مجموع vs مساحت (سبز=اول، قرمز=مرکب)')
ax.grid(True, alpha=0.3)
ax.legend(['مرکب', 'اول'], loc='upper left')

# ۲) Bar chart: الگوی سینوس × درصد اول
pattern_prime = {}
for d in data:
    pattern = f"{d['sin_a'][:3]}+{d['sin_b'][:3]}+{d['sin_c'][:3]}"
    if pattern not in pattern_prime:
        pattern_prime[pattern] = {'P': 0, 'C': 0}
    if d['is_prime_sum']:
        pattern_prime[pattern]['P'] += 1
    else:
        pattern_prime[pattern]['C'] += 1

patterns = sorted(pattern_prime.keys())
pcts = [pattern_prime[p]['P'] / (pattern_prime[p]['P'] + pattern_prime[p]['C']) * 100 for p in patterns]
counts = [pattern_prime[p]['P'] + pattern_prime[p]['C'] for p in patterns]

ax = axes[0, 1]
bars = ax.bar(patterns, pcts, color='steelblue', alpha=0.7)
for bar, count in zip(bars, counts):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f'n={count}', ha='center', fontsize=8)
ax.set_xlabel('الگوی سینوس (POS=+0.5، NEG=−0.5)')
ax.set_ylabel('درصد اول بودن')
ax.set_title('۲) الگوی سینوس × درصد اول بودن مجموع')
ax.axhline(y=39.0, color='red', linestyle='--', alpha=0.5, label='میانگین (۳۹٪)')
ax.legend()
ax.grid(True, alpha=0.3, axis='y')
plt.setp(ax.get_xticklabels(), rotation=45, ha='right')

# ۳) Bar chart: تعداد NEG × درصد اول
neg_prime = {0: {'P': 0, 'C': 0}, 1: {'P': 0, 'C': 0}, 2: {'P': 0, 'C': 0}, 3: {'P': 0, 'C': 0}}
for d in data:
    if d['is_prime_sum']:
        neg_prime[d['n_neg']]['P'] += 1
    else:
        neg_prime[d['n_neg']]['C'] += 1

negs = [0, 1, 2, 3]
pcts_neg = [neg_prime[n]['P'] / (neg_prime[n]['P'] + neg_prime[n]['C']) * 100 for n in negs]
counts_neg = [neg_prime[n]['P'] + neg_prime[n]['C'] for n in negs]

ax = axes[1, 0]
bars = ax.bar(negs, pcts_neg, color='orange', alpha=0.7)
for bar, count in zip(bars, counts_neg):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f'n={count}', ha='center', fontsize=10)
ax.set_xlabel('تعداد عوامل NEG (sin = −0.5) در پنجره')
ax.set_ylabel('درصد اول بودن')
ax.set_title('۳) تعداد NEG × درصد اول بودن مجموع')
ax.set_xticks(negs)
ax.axhline(y=39.0, color='red', linestyle='--', alpha=0.5, label='میانگین')
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

# ۴) Bar chart: sum mod 12 × درصد اول
mod12_prime = {}
for d in data:
    r = d['sum_mod12']
    if r not in mod12_prime:
        mod12_prime[r] = {'P': 0, 'C': 0}
    if d['is_prime_sum']:
        mod12_prime[r]['P'] += 1
    else:
        mod12_prime[r]['C'] += 1

mods = sorted(mod12_prime.keys())
pcts_mod = [mod12_prime[m]['P'] / (mod12_prime[m]['P'] + mod12_prime[m]['C']) * 100 for m in mods]
counts_mod = [mod12_prime[m]['P'] + mod12_prime[m]['C'] for m in mods]

ax = axes[1, 1]
bar_colors = ['green' if m in (1, 5, 7, 11) else 'gray' for m in mods]
bars = ax.bar(mods, pcts_mod, color=bar_colors, alpha=0.7)
for bar, count in zip(bars, counts_mod):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, f'n={count}', ha='center', fontsize=9)
ax.set_xlabel('sum mod 12')
ax.set_ylabel('درصد اول بودن')
ax.set_title('۴) sum mod 12 × درصد اول بودن (سبز=POS/NEG class)')
ax.set_xticks(mods)
ax.axhline(y=39.0, color='red', linestyle='--', alpha=0.5, label='میانگین')
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

# ۵) Distribution: مساحت × اول بودن مساحت رند شده
ax = axes[2, 0]
round_areas = [d['round_area'] for d in data if d['round_area'] >= 2]
round_primes = [d['is_prime_round'] for d in data if d['round_area'] >= 2]
log_areas = [math.log(a) for a in round_areas]

# هیستوگرام با log scale
bins = np.linspace(min(log_areas), max(log_areas), 20)
ax.hist([la for la, p in zip(log_areas, round_primes) if p], bins=bins, alpha=0.6, color='green', label='مساحت رند اول')
ax.hist([la for la, p in zip(log_areas, round_primes) if not p], bins=bins, alpha=0.6, color='red', label='مساحت رند مرکب')
ax.set_xlabel('log(مساحت رند شده)')
ax.set_ylabel('فراوانی')
ax.set_title('۵) توزیع مساحت × اول بودن مساحت رند شده')
ax.legend()
ax.grid(True, alpha=0.3)

# ۶) Scatter: gap_total vs area
gaps = [d['gap_total'] for d in data]
areas_2 = [d['area'] for d in data]
colors_2 = ['green' if d['is_prime_sum'] else 'red' for d in data]

ax = axes[2, 1]
ax.scatter(gaps, areas_2, c=colors_2, alpha=0.6, s=20)
ax.set_xlabel('فاصله‌ی کل (c − a)')
ax.set_ylabel('مساحت')
ax.set_title('۶) فاصله‌ی کل بین اعداد اول × مساحت (سبز=اول، قرمز=مرکب)')
ax.grid(True, alpha=0.3)
ax.legend(['مرکب', 'اول'], loc='upper left')

# ذخیره
output_path = '/home/z/my-project/download/sinus_method/correlation_charts.png'
plt.savefig(output_path, dpi=120, bbox_inches='tight')
print(f"\n💾 نمودار ذخیره شد: {output_path}")
print(f"   حجم: {__import__('os').path.getsize(output_path):,} bytes")
