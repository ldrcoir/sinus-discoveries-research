# -*- coding: utf-8 -*-
"""
🌊 زنجیره‌های مرسن — گام ۵: جست‌وجوی عمیق، دور ۱ (The Deep Scan)
=================================================================
نقش در خط لوله: متن Zenodo فقط تا k = 100,000 رفته بود؛ این‌جا با
همان ماشین غربالیِ راستی‌آزمایی M(1237) تا k = 2×10⁸ (دو هزار برابر
عمیق‌تر) برای هر ۸ عنصر آخر می‌رویم: q = 2kp+1، غربال قطعی اول بودن،
سپس 2^p ≡ 1 (mod q).
گام بعدی: chain_06_deep_scan_round2.py (راستی‌آزمایی عوامل تازه)

گسترش جستجوی عامل برای عناصر آخرِ زنجیره‌های تجزیه‌ی مرسن (متن Zenodo).
متن فقط تا k=100,000 رفته بود؛ این‌جا با همان ماشین غربالیِ راستی‌آزمایی M(1237)
تا k=2e8 (دو هزار برابر عمیق‌تر) برای هر ۸ عنصر آخر می‌رویم.
q = 2kp + 1 ، غربال قطعی اول بودن، سپس 2^p ≡ 1 (mod q).
"""
import math, time, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "output")
os.makedirs(OUT_DIR, exist_ok=True)
OUT = open(os.path.join(OUT_DIR, "chain_deep_scan_round1.txt"), "w", encoding="utf-8")
def log(s=""):
    print(s); OUT.write(s + "\n"); OUT.flush()

def small_prime_list(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = False
    return np.flatnonzero(sieve).tolist()

def search(p, k_lo, k_hi):
    two_p = 2 * p
    qmax = two_p * k_hi + 1
    sqr = math.isqrt(qmax) + 1
    base = small_prime_list(sqr)
    residues = []
    for l in base:
        if two_p % l == 0:
            continue
        r = (-pow(two_p, -1, l)) % l
        residues.append((l, r))
    self_ks = [(l - 1) // two_p for l in base if (l - 1) % two_p == 0]
    found, n_primes, k0 = [], 0, k_lo
    BLOCK = 10_000_000
    t0 = time.time()
    while k0 < k_hi:
        k1 = min(k0 + BLOCK, k_hi)
        size = k1 - k0
        arr = np.ones(size, dtype=bool)
        for l, r in residues:
            idx = (r - k0) % l
            if idx < size:
                arr[idx::l] = False
        for ks_ in self_ks:
            if k0 <= ks_ < k1:
                arr[ks_ - k0] = True
        ks = np.flatnonzero(arr)
        qs = (two_p * (k0 + ks) + 1).tolist()
        n_primes += len(qs)
        for q in qs:
            if pow(2, p, q) == 1:
                found.append(q)
        k0 = k1
    return found, n_primes, time.time() - t0

LAST = [4703, 28875361, 8258911, 6361, 179951, 228479, 198839, 2349023]
K_HI = 200_000_000

print("=" * 84)
print(f"جستجوی عمیق عامل بعدی برای عناصر آخر زنجیره‌ها — k تا {K_HI:,} (متن: فقط 100,000)")
print("=" * 84)
any_found = False
for p in LAST:
    found, npr, dt = search(p, 1, K_HI)
    qmax = 2 * p * K_HI + 1
    if found:
        any_found = True
        print(f"  M({p}): کران q < {qmax:.3e} ({len(str(qmax))} رقم) | اول‌ها: {npr:,} | "
              f"⭐ عامل یافت شد: {found}  [{dt:.0f}s]")
    else:
        print(f"  M({p}): کران q < {qmax:.3e} ({len(str(qmax))} رقم) | اول‌ها: {npr:,} | "
              f"هیچ عامل اول دیگری یافت نشد  [{dt:.0f}s]")
print("=" * 84)
print("جمع‌بندی: " + ("عامل جدید پیدا شد — زنجیره‌ها قابل تمدیدند!" if any_found
      else "هیچ عامل جدیدی در بازه‌ی k ≤ 2×10⁸ یافت نشد — توقف‌های متن، توقفِ محاسباتیِ"))
print("در کرانِ بسیار عمیق‌تری (حداقل ۲۰۰۰ برابر متن) نیز برقرار است.")
