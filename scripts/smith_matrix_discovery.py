#!/usr/bin/env python3
"""
ایده‌ی کاملاً جدید: ماتریس Smith با اعداد اول
============================================
ماتریس Smith: S[i,j] = gcd(p_i, p_j)

برای پرایم‌های متوالی p_0, p_1, ..., p_n:
  S[i,i] = p_i
  S[i,j] = gcd(p_i, p_j) = 1 برای i ≠ j

پس ماتریس Smith با پرایم‌ها:
  S = [[p_0, 1, 1, ..., 1],
       [1, p_1, 1, ..., 1],
       [1, 1, p_2, ..., 1],
       ...
       [1, 1, 1, ..., p_n]]

این ماتریس‌ها در نظریه‌ی اعداد جبر خطی مهم هستند!
ولی با پرایم‌ها احتمالاً کم بررسی شده‌اند.

فرمول دترمینان:
  det(S) = ∏ p_i * [1 + sum(1/p_i)]
        = ∏ p_i + sum(∏ p_j, j ≠ i)
"""
import sys, math, json
sys.set_int_max_str_digits(500000)
from sympy import isprime, nextprime, Matrix, factorint, gcd

def get_sin_class(n):
    if n == 0: return ('ZERO', 0.0, 0)
    r = n % 12
    if r in (1, 5):  return ('POS', +0.5, r)
    elif r in (7, 11): return ('NEG', -0.5, r)
    elif r == 0: return ('ZERO', 0.0, r)
    return ('OTHER', 0, r)


def build_smith_matrix(primes, n):
    """S[i,j] = gcd(p_i, p_j) — برای پرایم‌ها: ۱ اگه i≠j، p_i اگه i=j"""
    if len(primes) < n:
        return None
    M = Matrix(n, n, lambda i, j: gcd(primes[i], primes[j]))
    return M


def build_lcm_matrix(primes, n):
    """L[i,j] = lcm(p_i, p_j) — برای پرایم‌ها: p_i*p_j اگه i≠j، p_i اگه i=j"""
    if len(primes) < n:
        return None
    def lcm(a, b):
        return a * b // gcd(a, b)
    M = Matrix(n, n, lambda i, j: lcm(primes[i], primes[j]))
    return M


def main():
    print("=" * 100)
    print("🚀 ماتریس‌های Smith و LCM با اعداد اول (ایده‌ی کاملاً جدید)")
    print("=" * 100)
    
    # تولید پرایم‌ها
    primes = []
    p = 2
    while p < 50000:
        primes.append(p)
        p = nextprime(p)
    print(f"تعداد پرایم: {len(primes)}")
    
    # ====================
    # بخش ۱: ماتریس Smith (gcd)
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۱: ماتریس‌های Smith (gcd matrix) با اعداد اول")
    print("=" * 100)
    print("""
ماتریس Smith با پرایم‌ها (n×n):
  [[p_0, 1, 1, ..., 1],
   [1, p_1, 1, ..., 1],
   [1, 1, p_2, ..., 1],
   ...
   [1, 1, 1, ..., p_{n-1}]]

فرمول دترمینان (یادگیری ما):
  det(S) = ∏ p_i * (1 + sum_i(1/p_i))
        = ∏ p_i + sum_i(∏_{j≠i} p_j)
""")
    
    smith_prime_count = 0
    smith_results = []
    
    for n in [2, 3, 4, 5, 6, 7, 8]:
        print(f"\n📊 ماتریس Smith {n}×{n}:")
        for start in range(20):
            if start + n > len(primes):
                break
            sub_primes = primes[start:start + n]
            S = build_smith_matrix(sub_primes, n)
            if S is None:
                continue
            
            det = int(S.det())
            abs_det = abs(det)
            is_p = isprime(abs_det) if abs_det >= 2 else False
            
            cls, _, _ = get_sin_class(det)
            
            if is_p:
                type_str = "✅P"
                smith_prime_count += 1
                factors_str = "اول!"
            elif abs_det >= 2:
                factors = factorint(abs_det)
                factor_list = []
                for f, e in factors.items():
                    factor_list.append(f"{f}^{e}" if e > 1 else str(f))
                if det < 0:
                    factor_list = ['-1'] + factor_list
                factors_str = " × ".join(factor_list)
                type_str = "❌C"
            else:
                factors_str = f"|det|={abs_det}"
                type_str = "—"
            
            print(f"  {type_str} شروع با {sub_primes[0]}: {sub_primes} → det = {det} {('('+factors_str+')') if not is_p else ''}")
            
            smith_results.append({
                'n': n,
                'start': sub_primes[0],
                'primes': sub_primes,
                'det': det,
                'is_prime': is_p,
                'factors': factors_str,
            })
    
    print(f"\n🎯 Smith: {smith_prime_count} ماتریس اول")
    
    # ====================
    # بخش ۲: ماتریس LCM
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۲: ماتریس‌های LCM با اعداد اول")
    print("=" * 100)
    
    lcm_prime_count = 0
    lcm_results = []
    
    for n in [2, 3, 4]:
        print(f"\n📊 ماتریس LCM {n}×{n}:")
        for start in range(15):
            if start + n > len(primes):
                break
            sub_primes = primes[start:start + n]
            L = build_lcm_matrix(sub_primes, n)
            if L is None:
                continue
            
            det = int(L.det())
            abs_det = abs(det)
            is_p = isprime(abs_det) if abs_det >= 2 else False
            
            if is_p:
                type_str = "✅P"
                lcm_prime_count += 1
                factors_str = "اول!"
            elif abs_det >= 2:
                factors = factorint(abs_det)
                factor_list = []
                for f, e in factors.items():
                    factor_list.append(f"{f}^{e}" if e > 1 else str(f))
                if det < 0:
                    factor_list = ['-1'] + factor_list
                factors_str = " × ".join(factor_list)
                type_str = "❌C"
            else:
                factors_str = f"|det|={abs_det}"
                type_str = "—"
            
            print(f"  {type_str} شروع با {sub_primes[0]}: {sub_primes} → det = {det}")
            
            lcm_results.append({
                'n': n,
                'start': sub_primes[0],
                'primes': sub_primes,
                'det': det,
                'is_prime': is_p,
                'factors': factors_str,
            })
    
    print(f"\n🎯 LCM: {lcm_prime_count} ماتریس اول")
    
    # ====================
    # بخش ۳: فرمول دترمینان Smith — تحلیل جالب!
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۳: تحلیل فرمول دترمینان Smith")
    print("=" * 100)
    
    print("""
فرمول دترمینان Smith n×n با پرایم‌ها:
  S = [[p_1, 1, 1, ..., 1],
       [1, p_2, 1, ..., 1],
       ...
       [1, 1, 1, ..., p_n]]

با افزودن-حذف سطر-ستون:
  det(S) = p_1 * p_2 * ... * p_n * (1 + 1/p_1 + 1/p_2 + ... + 1/p_n)
        = ∏ p_i + Σ_i ∏_{j≠i} p_j

مثلاً برای n=2:
  det([[p_1, 1], [1, p_2]]) = p_1 * p_2 - 1
  
برای n=3:
  det([[p_1, 1, 1], [1, p_2, 1], [1, 1, p_3]])
  = p_1 * p_2 * p_3 - p_1 - p_2 - p_3 + 2
  = primorial - sum + 2
""")
    
    # بررسی مقادیر خاص
    print("\nبررسی فرمول برای n=2 با مقادیر خاص:")
    print(f"  {'p_1':<5} {'p_2':<5} {'p_1*p_2 - 1':<15} {'اول؟'}")
    print(f"  " + "-" * 40)
    for i in range(20):
        p1 = primes[i]
        p2 = primes[i+1]
        det_val = p1 * p2 - 1
        is_p = isprime(det_val)
        print(f"  {p1:<5} {p2:<5} {det_val:<15} {'✅' if is_p else '❌'}")
    
    # محاسبه تعداد اول در ۱۰۰ مورد
    print("\nبررسی ۱۰۰ ماتریس Smith ۲×۲ (با شروع‌های مختلف):")
    smith_2x2_prime_count = 0
    for start in range(100):
        if start + 2 > len(primes):
            break
        p1 = primes[start]
        p2 = primes[start + 1]
        det_val = p1 * p2 - 1
        if isprime(det_val):
            smith_2x2_prime_count += 1
    print(f"  Smith ۲×۲: {smith_2x2_prime_count}/۱۰۰ = {smith_2x2_prime_count}%")
    
    print("\nبررسی ۱۰۰ ماتریس Smith ۳×۳:")
    smith_3x3_prime_count = 0
    for start in range(100):
        if start + 3 > len(primes):
            break
        p1, p2, p3 = primes[start], primes[start+1], primes[start+2]
        det_val = p1 * p2 * p3 - p1 - p2 - p3 + 2
        if isprime(det_val):
            smith_3x3_prime_count += 1
    print(f"  Smith ۳×۳: {smith_3x3_prime_count}/۱۰۰ = {smith_3x3_prime_count}%")
    
    print("\nبررسی ۱۰۰ ماتریس Smith ۴×۴:")
    smith_4x4_prime_count = 0
    for start in range(100):
        if start + 4 > len(primes):
            break
        p1, p2, p3, p4 = primes[start], primes[start+1], primes[start+2], primes[start+3]
        # فرمول برای ۴×۴
        # det = p1*p2*p3*p4 * (1 + 1/p1 + 1/p2 + 1/p3 + 1/p4)
        # = p1*p2*p3*p4 + p2*p3*p4 + p1*p3*p4 + p1*p2*p4 + p1*p2*p3
        primorial = p1 * p2 * p3 * p4
        sum_triple = p2*p3*p4 + p1*p3*p4 + p1*p2*p4 + p1*p2*p3
        det_val = primorial + sum_triple
        if isprime(det_val):
            smith_4x4_prime_count += 1
    print(f"  Smith ۴×۴: {smith_4x4_prime_count}/۱۰۰ = {smith_4x4_prime_count}%")
    
    # ====================
    # بخش ۴: کشف جالب — فرمول primorial - sum
    # ====================
    print("\n" + "=" * 100)
    print("🎯 بخش ۴: کشف جالب — فرمول primorial و Smith")
    print("=" * 100)
    
    print("""
برای ماتریس Smith ۲×۲ با {p, q}:
  det = p*q - 1

برای ۳×۳ با {p, q, r}:
  det = p*q*r - (p + q + r) + 2

کشف جالب: 
  برای n=2 با شروع با ۲، ۳:
    det = 2*3 - 1 = 5  (اول!)
  
  برای n=2 با شروع با ۳، ۵:
    det = 3*5 - 1 = 14 = 2*7  (مرکب)
  
  برای n=2 با شروع با ۵، ۷:
    det = 5*7 - 1 = 34 = 2*17  (مرکب)
  
  برای n=2 با شروع با ۱۱، ۱۳:
    det = 11*13 - 1 = 142 = 2*71  (مرکب)
""")
    
    # نکته‌ی ریاضی
    print("""
نکته‌ی ریاضی:
  برای n=2 با پرایم‌های فرد p, q:
    p*q = فرد * فرد = فرد
    p*q - 1 = فرد - 1 = زوج
  پس اگه p*q - 1 = 2 → ممکن است اول (تنها عدد اول زوج)
  اگه p*q - 1 > 2 و زوج → حتماً مرکب!
  
  تنها استثنا: p=2, q=3 → 2*3 - 1 = 5  (اول!)
""")
    
    # ====================
    # بخش ۵: خلاصه‌ی نهایی
    # ====================
    print("\n" + "=" * 100)
    print("📊 خلاصه‌ی کشفیات")
    print("=" * 100)
    
    print(f"""
جدول کشفیات (Smith):
  Smith ۲×۲ (۱۰۰):     {smith_2x2_prime_count} دترمینان اول
  Smith ۳×۳ (۱۰۰):     {smith_3x3_prime_count} دترمینان اول
  Smith ۴×۴ (۱۰۰):     {smith_4x4_prime_count} دترمینان اول

جدول کشفیات (Hankel از جلسه‌ی قبل):
  Hankel ۳×۳ (۱۰۰):    ۱ دترمینان اول (شروع با ۲)
  Hankel ۴×۴ (۱۰۰):    ۰ دترمینان اول
  Hankel ۵×۵ (۵۰):     ۰ دترمینان اول

جدول کشفیات (Circulant):
  Circulant ۲×۲:       ۱ دترمینان اول (شروع با ۲)
""")
    
    # ذخیره
    output_path = '/home/z/my-project/download/sinus_method/smith_matrix_discovery.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'smith_results': smith_results,
            'lcm_results': lcm_results,
            'smith_2x2_prime_count': smith_2x2_prime_count,
            'smith_3x3_prime_count': smith_3x3_prime_count,
            'smith_4x4_prime_count': smith_4x4_prime_count,
        }, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path}")


if __name__ == '__main__':
    main()
