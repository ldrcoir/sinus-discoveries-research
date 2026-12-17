# -*- coding: utf-8 -*-
"""
🌊 زنجیره‌های مرسن — گام ۷: جست‌وجوی عمیق، دور ۳ (The Third Pass)
==================================================================
نقش در خط لوله: یک دور دیگر برای عناصر جدیدِ دور ۲:
274175401 (زنجیره‌ی ۷۱)، 212661795503 (زنجیره‌ی ۸۳)،
456717874684562671 (زنجیره‌ی ۵۳).
گام بعدی: chain_08_final_stamp.py (مُهر نهایی و جدول اصلاح‌شده)

مرحله ۳ — یک دور دیگر برای عناصر جدید: 274175401، 212661795503، 456717874684562671
"""
import math, time, os
import numpy as np
from sympy import isprime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "output")
os.makedirs(OUT_DIR, exist_ok=True)
OUT = open(os.path.join(OUT_DIR, "chain_deep_scan_round3.txt"), "w", encoding="utf-8")
def log(s=""):
    print(s); OUT.write(s + "\n"); OUT.flush()

def small_prime_list(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = False
    return np.flatnonzero(sieve).tolist()

def search_det(p, k_hi):
    two_p = 2 * p
    base = small_prime_list(math.isqrt(two_p * k_hi + 1) + 1)
    residues = []
    for l in base:
        if two_p % l == 0:
            continue
        residues.append((l, (-pow(two_p, -1, l)) % l))
    self_ks = [(l - 1) // two_p for l in base if (l - 1) % two_p == 0]
    found, n_pr, k0 = [], 0, 0
    BLOCK = 10_000_000
    t0 = time.time()
    while k0 < k_hi:
        k1 = min(k0 + BLOCK, k_hi)
        arr = np.ones(k1 - k0, dtype=bool)
        for l, r in residues:
            idx = (r - k0) % l
            if idx < k1 - k0:
                arr[idx::l] = False
        for ks_ in self_ks:
            if k0 <= ks_ < k1:
                arr[ks_ - k0] = True
        ks = np.flatnonzero(arr)
        qs = (two_p * (k0 + ks) + 1).tolist()
        n_pr += len(qs)
        for q in qs:
            if pow(2, p, q) == 1:
                found.append(q)
        k0 = k1
    return found, n_pr, time.time() - t0

def search_light(p, k_hi):
    two_p = 2 * p
    base = small_prime_list(1_000_000)
    residues = []
    for l in base:
        if two_p % l == 0:
            continue
        residues.append((l, (-pow(two_p, -1, l)) % l))
    found, n_pr, n_cand, k0 = [], 0, 0, 0
    BLOCK = 1_000_000
    t0 = time.time()
    while k0 < k_hi:
        k1 = min(k0 + BLOCK, k_hi)
        arr = np.ones(k1 - k0, dtype=bool)
        for l, r in residues:
            idx = (r - k0) % l
            if idx < k1 - k0:
                arr[idx::l] = False
        ks = np.flatnonzero(arr)
        n_cand += len(ks)
        for k_ in ks.tolist():
            q = two_p * (k0 + k_) + 1
            if isprime(q):
                n_pr += 1
                if pow(2, p, q) == 1:
                    found.append(q)
        k0 = k1
    return found, n_cand, n_pr, time.time() - t0

log("دور ۳ — عناصر جدیدِ آخر زنجیره‌های ۷۱، ۸۳، ۵۳")
jobs = [
    (274175401, 50_000_000, "light"),    # زنجیره 71
    (212661795503, 5_000_000, "light"),  # زنجیره 83
    (456717874684562671, 5_000_000, "light"),  # زنجیره 53
]
for p, K, mode in jobs:
    qmax = 2 * p * K + 1
    if mode == "det":
        found, n, dt = search_det(p, K)
        log(f"  M({p:,}): k ≤ {K:,} (q < {qmax:.3e}, {len(str(qmax))} رقم) | اول‌ها: {n:,} | عامل: {found if found else '—'}  [{dt:.0f}s]")
    else:
        found, nc, n, dt = search_light(p, K)
        log(f"  M({p:,}): k ≤ {K:,} (q < {qmax:.3e}, {len(str(qmax))} رقم) | بازمانده: {nc:,} | اول: {n:,} | عامل: {found if found else '—'}  [{dt:.0f}s]")
    if found:
        q = min(found)
        k = (q - 1) // (2 * p)
        ok = isprime(q) and pow(2, p, q) == 1 and (q - 1) % (2 * p) == 0
        log(f"        ⇒ F({p:,}) = {q:,}  | k = {k:,} | راستی‌آزمایی: {'PASS' if ok else 'FAIL'}")

log()
log("پایان — " + time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()))
OUT.close()
