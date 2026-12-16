# -*- coding: utf-8 -*-
"""بخش‌های D/E/F: Lucas-Lehmer برای M(23209)، k واقعی پرش‌ها، پوشش k≤100,000"""
import time

def lucas_lehmer(p):
    m = (1 << p) - 1
    s = 4
    for _ in range(p - 2):
        s = (s * s - 2) % m
    return s == 0

print("=" * 78)
print("بخش D — آزمون Lucas-Lehmer برای M(23209) (ادعای متن: عدد اول مرسن است)")
print("=" * 78)
t1 = time.time()
ll = lucas_lehmer(23209)
print(f"  M(23209) اول است؟ {ll}   [زمان: {time.time()-t1:.1f}s]")

print()
print("=" * 78)
print("بخش E — k واقعی پرش‌ها (متن می‌گوید 29→233 با k=8 و 47→2351 با k=50)")
print("=" * 78)
def k_real(p, q):
    return (q - 1) // (2 * p)
for p, q, claimed in [(29, 233, 8), (47, 2351, 50), (11, 23, 1), (23, 47, 1), (2351, 4703, 1)]:
    print(f"  پرش {p} → {q}: k واقعی در قرارداد q=2kp+1 برابر {k_real(p,q)}"
          f"  | متن ادعا کرده k={claimed}"
          f"  | در قرارداد q=kp+1 (k زوج) برابر {2*k_real(p,q)}")

print()
print("=" * 78)
print("بخش F — پوشش واقعی «k تا 100,000» به ازای آخرین عضو هر زنجیره (چند رقمی؟)")
print("=" * 78)
for last in [4703, 28875361, 8258911, 6361, 179951, 228479, 198839, 2349023]:
    bound = 2 * 100_000 * last + 1
    digits = len(str(bound))
    print(f"  آخرین عضو {last:8d}: کران عامل بعدی  q < 2·10⁵·{last}+1 = {bound:,}  ({digits} رقم)")
