# -*- coding: utf-8 -*-
"""
چه چیزی بهتر از sin(30p°) است؟ — راستی‌آزمایی عددی
ادعای اصلی: برای gcd(n,6)=1:
    sin(30n°) = ½ · (−1/n) = ½ · (−1)^((n−1)/2)     [نماد ژاکوبی = مکمل اول تقابل درجه دوم]
و ساختار کامل mod 12 = جفتِ کاراکتر (−1/n) و (3/n).
و برای عوامل مرسن: (2/q) = +1 ⟺ q ≡ ±1 (mod 8)  [مکمل دوم].
"""
from sympy import jacobi_symbol, isprime
from sympy.functions.elementary.trigonometric import sin as _sin
import math

OUT = open("/home/z/my-project/download/sinus_jacobi_verification.txt", "w", encoding="utf-8")
def log(s=""):
    print(s); OUT.write(s + "\n"); OUT.flush()

def sin30(n):
    """sin(30n°) دقیق برای n صحیح — بازه [0,360)"""
    r = (n % 12) * 30
    return {0: 0.0, 30: 0.5, 60: math.sqrt(3)/2, 90: 1.0, 120: math.sqrt(3)/2,
            150: 0.5, 180: 0.0, 210: -0.5, 240: -math.sqrt(3)/2, 270: -1.0,
            300: -math.sqrt(3)/2, 330: -0.5}[r]

log("=" * 80)
log("۱) هم‌ارزی sin(30n°) = ½·(−1/n) برای همه‌ی gcd(n,6)=1 تا n = 200,000")
log("=" * 80)
bad = 0
tested = 0
for n in range(5, 200_001):
    if math.gcd(n, 6) != 1:
        continue
    lhs = sin30(n)
    rhs = 0.5 * jacobi_symbol(-1, n)
    tested += 1
    if abs(lhs - rhs) > 1e-12:
        bad += 1
        if bad < 5:
            log(f"  ✗ n={n}: sin={lhs}, ½·(−1/n)={rhs}")
log(f"  آزموده: {tested:,} | ناسازگار: {bad}  ==> {'PASS ✓' if bad == 0 else 'FAIL'}")

log()
log("=" * 80)
log("۲) قضیه‌ی سینوس = تجزیه‌پذیری کاملِ نماد ژاکوبی (−1/·)")
log("=" * 80)
# sin(30·ab°) = sign(a)·sign(b)·sin(30·|ab|°)... به‌صورت کلاس‌ها:
bad2 = 0
for a in range(5, 500):
    if math.gcd(a, 6) != 1:
        continue
    for b in range(5, 500):
        if math.gcd(b, 6) != 1:
            continue
        lhs = 2 * sin30(a * b)          # ∈ {−1, +1}
        rhs = (2 * sin30(a)) * (2 * sin30(b))
        if lhs != rhs:
            bad2 += 1
log(f"  برای همه‌ی جفت‌های a,b<500 با gcd=1: (−1/ab) = (−1/a)(−1/b) | ناسازگار: {bad2}"
    f"  ==> {'PASS ✓' if bad2 == 0 else 'FAIL'}")

log()
log("=" * 80)
log("۳) جدول کلاس‌ها = جفت کاراکتر (χ₄, χ₃)")
log("=" * 80)
log("  r mod 12 | (−1/r) | (3/r) | sin(30r°) | کلاس سینوس")
for r in (1, 5, 7, 11):
    log(f"  {r:8d} | {int(jacobi_symbol(-1, r)):+6d} | {int(jacobi_symbol(3, r)):+5d} | "
        f"{sin30(r):+9.1f} | {'POS' if sin30(r) > 0 else 'NEG'}")

log()
log("=" * 80)
log("۴) برای عوامل مرسن: (2/q) = +1 ⟺ q ≡ ±1 (mod 8) — فیلتر عملی جستجو")
log("=" * 80)
from sympy import primerange
mers_factors = []
for p in list(primerange(3, 200)):
    for q in primerange(3, 500_000):
        if (q - 1) % (2 * p) == 0 and pow(2, p, q) == 1:
            mers_factors.append((p, q))
            break  # فقط کوچک‌ترین
bad3 = 0
log(f"  تعداد عوامل آزموده (کوچک‌ترین عامل M(p) برای p اول < 200): {len(mers_factors)}")
for p, q in mers_factors:
    if (q % 8) not in (1, 7) or jacobi_symbol(2, q) != 1:
        bad3 += 1
        log(f"  ✗ q={q} (p={p}): q mod 8 = {q % 8}")
log(f"  همه‌ی عوامل q ≡ ±1 (mod 8) و (2/q)=+1 دارند؟ {'بله ✓' if bad3 == 0 else f'خیر ({bad3})'}")

log()
log("=" * 80)
log("نتیجه: sin(30n°) دقیقاً ½·(−1/n) است؛ جایگزین بهتر = خودِ نماد ژاکوبی")
log("(−1/n) برای علامت و (3/n) برای تفکیک {1,5} از {7,11}؛ و برای فاکتور مرسن (2/q)=+1.")
log("=" * 80)
OUT.close()
