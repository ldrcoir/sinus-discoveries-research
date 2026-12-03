#!/usr/bin/env python3
"""
آزمایش: مجموع ۳ عدد اول متوالی → آیا اول است؟
================================================
از ۵ شروع می‌کنیم:
  پنجره ۱: 5, 7, 11  → مجموع = 23 (اول؟)
  پنجره ۲: 7, 11, 13 → مجموع = 31 (اول؟)
  پنجره ۳: 11, 13, 17 → مجموع = 41 (اول؟)
  ...تا اولی که مجموع > 1000

به افتخار EhsanMoradMaryamAlasvandi
"""
import sys
sys.set_int_max_str_digits(100000)
from sympy import isprime, nextprime

# تولید همه‌ی پرایم‌های تا ۱۰۰۰ (حد کافی)
LIMIT = 1000

# تولید پرایم‌ها
primes = []
p = 5
while p < LIMIT * 5:  # فضای کافی برای کلید
    primes.append(p)
    p = nextprime(p)

print("=" * 80)
print("🔢 آزمایش: مجموع ۳ عدد اول متوالی")
print("=" * 80)
print(f"پرایم‌های تولید‌شده تا {LIMIT*5}: {len(primes)} عدد")
print()

print(f"{'#':<5} {'p1':<8} {'p2':<8} {'p3':<8} {'sum':<10} {'اول؟':<8}")
print("-" * 50)

prime_count = 0
composite_count = 0
prime_sums = []
composite_sums = []

# محدود کنیم تا مجموع < 1000 (طبق درخواست)
for i in range(len(primes) - 2):
    p1, p2, p3 = primes[i], primes[i+1], primes[i+2]
    s = p1 + p2 + p3
    
    if s > LIMIT:
        break
    
    if isprime(s):
        result = "✅ اول"
        prime_count += 1
        prime_sums.append((p1, p2, p3, s))
    else:
        result = "❌ مرکب"
        composite_count += 1
        composite_sums.append((p1, p2, p3, s))
    
    print(f"{i+1:<5} {p1:<8} {p2:<8} {p3:<8} {s:<10} {result}")

print()
print("=" * 80)
print("📊 خلاصه")
print("=" * 80)
total = prime_count + composite_count
print(f"کل مجموع‌ها بررسی‌شده (تا {LIMIT}): {total}")
print(f"  ✅ مجموع‌های اول:    {prime_count} ({prime_count/total*100:.1f}%)")
print(f"  ❌ مجموع‌های مرکب:  {composite_count} ({composite_count/total*100:.1f}%)")

print()
print(f"📋 همه‌ی موارد اول (مجموع = عدد اول):")
print(f"  {'#':<5} {'p1':<8} {'p2':<8} {'p3':<8} {'sum':<10}")
print(f"  " + "-" * 45)
for i, (p1, p2, p3, s) in enumerate(prime_sums):
    print(f"  {i+1:<5} {p1:<8} {p2:<8} {p3:<8} {s:<10}")

print()
print(f"📋 همه‌ی موارد مرکب (مجموع = عدد مرکب):")
print(f"  {'#':<5} {'p1':<8} {'p2':<8} {'p3':<8} {'sum':<10} {'فاکتورها'}")
print(f"  " + "-" * 65)
for i, (p1, p2, p3, s) in enumerate(composite_sums):
    from sympy import factorint
    factors = factorint(s)
    factor_str = " × ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in factors.items())
    print(f"  {i+1:<5} {p1:<8} {p2:<8} {p3:<8} {s:<10} {factor_str}")
