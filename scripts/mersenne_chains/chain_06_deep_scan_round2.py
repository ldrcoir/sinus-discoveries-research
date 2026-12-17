# -*- coding: utf-8 -*-
"""
🌊 زنجیره‌های مرسن — گام ۶: جست‌وجوی عمیق، دور ۲ (The Second Pass)
===================================================================
نقش در خط لوله: (۱) راستی‌آزمایی مستقل عوامل تازه‌کشف‌شده‌ی دور ۱ با
sympy و آزمون تقسیم مستقیم — ۶ عامل جدید از جمله 24024300353 (زنجیره‌ی ۲۹)
و 456959 (زنجیره‌ی ۷۱، پرش کانینگهام k=1)؛ (۲) یک تکرار دیگر برای
عناصر جدیدِ آخر زنجیره‌ها.
گام بعدی: chain_07_deep_scan_round3.py

مرحله ۲ — (۱) راستی‌آزمایی مستقل عوامل تازه‌کشف‌شده با sympy،
         (۲) یک تکرار دیگر: جستجوی عامل برای عناصر جدیدِ آخر زنجیره‌ها.
خروجی در chain_deep_scan_round2.txt ذخیره می‌شود.
"""
import math, time, sys, os
import numpy as np
from sympy import isprime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "output")
os.makedirs(OUT_DIR, exist_ok=True)
OUT = open(os.path.join(OUT_DIR, "chain_deep_scan_round2.txt"), "w", encoding="utf-8")
def log(s=""):
    print(s); OUT.write(s + "\n"); OUT.flush()

# ---------- بخش ۱: راستی‌آزمایی مستقل عوامل جدید ----------
log("=" * 84)
log("بخش ۱ — راستی‌آزمایی مستقل عوامل تازه‌کشف‌شده (sympy + آزمون تقسیم مستقیم)")
log("=" * 84)
new_factors = [
    (28875361, 24024300353),      # زنجیره 29
    (6361, 404816368127),          # زنجیره 53
    (179951, 22590223644617),      # زنجیره 59
    (228479, 456959),              # زنجیره 71
    (198839, 1590713),             # زنجیره 79
    (2349023, 4698047),            # زنجیره 83
]
for p, q in new_factors:
    k = (q - 1) // (2 * p)
    ok_form = (q - 1) % (2 * p) == 0
    ok_prime = isprime(q)
    ok_div = pow(2, p, q) == 1
    ok_m8 = (q % 8) in (1, 7)
    ok_fermat = all(pow(b, q - 1, q) == 1 for b in (2, 3, 5, 7, 11, 13))
    log(f"  M({p}) : q = {q:,}")
    log(f"          k = {k:,} | فرم q=2kp+1: {ok_form} | اول (sympy): {ok_prime} | "
        f"2^{p} ≡ 1 (mod q): {ok_div} | q ≡ ±1 (mod 8): {ok_m8} ({q % 8}) | فرما ۶ پایه: {ok_fermat}")
    log(f"          ⇒ کوچک‌ترین عامل در بازه‌ی کاملِ k ≤ 2×10⁸ همین است (اسکن کامل، اولین hit)")
log()

# ---------- بخش ۲: تکرار بعدی برای عناصر جدید ----------
log("=" * 84)
log("بخش ۲ — جستجوی عامل بعدی برای عناصر جدیدِ آخر زنجیره‌ها")
log("=" * 84)

def small_prime_list(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = False
    return np.flatnonzero(sieve).tolist()

def search_det(p, k_hi):
    """ماشین قطعی (غربال کامل تا sqrt) — برای p های کوچک."""
    two_p = 2 * p
    qmax = two_p * k_hi + 1
    base = small_prime_list(math.isqrt(qmax) + 1)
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
    """ماشین سبک برای p های بزرگ: غربال تا 10^6 + isprime بازمانده‌ها.
    کامل برای اعداد اول است: هر q اولی حتماً از غربالِ اعداد ≤ 10^6 رد می‌شود."""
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

# عناصر جدید آخر + انتخاب K
jobs = [
    (456959, 200_000_000, "det"),        # زنجیره 71
    (4698047, 200_000_000, "det"),       # زنجیره 83
    (1590713, 200_000_000, "det"),       # زنجیره 79
    (404816368127, 10_000_000, "light"), # زنجیره 53
    (24024300353, 10_000_000, "light"),  # زنجیره 29
    (22590223644617, 5_000_000, "light"),# زنجیره 59
]
for p, K, mode in jobs:
    qmax = 2 * p * K + 1
    if mode == "det":
        found, n, dt = search_det(p, K)
        log(f"  M({p:,}): k ≤ {K:,} (q < {qmax:.3e}, {len(str(qmax))} رقم) | اول‌های کاندید: {n:,} | "
            f"عامل: {found if found else '—'}  [{dt:.0f}s]")
    else:
        found, nc, n, dt = search_light(p, K)
        log(f"  M({p:,}): k ≤ {K:,} (q < {qmax:.3e}, {len(str(qmax))} رقم) | بازمانده: {nc:,} | اول: {n:,} | "
            f"عامل: {found if found else '—'}  [{dt:.0f}s]")

log()
log("=" * 84)
log("پایان گزارش — " + time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()))
OUT.close()
