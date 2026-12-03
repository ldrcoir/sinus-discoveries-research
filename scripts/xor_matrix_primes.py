#!/usr/bin/env python3
"""
ایده‌ی کاملاً جدید: ماتریس XOR با اعداد اول
=========================================
M[i,j] = p_i XOR p_j  (بیت به بیت)

این ماتریس:
  - در نظریه‌ی کدگذاری مهم است (کدهای خطی)
  - در رمزنگاری استفاده می‌شود
  - ولی برای اعداد اول احتمالاً بررسی نشده!

ویژگی‌ها:
  - M[i,i] = 0 (چون p_i XOR p_i = 0)
  - M[i,j] = M[j,i] (متقارن)
  - M[i,j] < 2^max_bits
"""
import sys, math, json
sys.set_int_max_str_digits(500000)
from sympy import isprime, nextprime, Matrix, factorint


def get_sin_class(n):
    if n == 0: return ('ZERO', 0.0, 0)
    r = n % 12
    if r in (1, 5):  return ('POS', +0.5, r)
    elif r in (7, 11): return ('NEG', -0.5, r)
    return ('OTHER', 0, r)


def build_xor_matrix(primes, n):
    """M[i,j] = p_i XOR p_j"""
    if len(primes) < n:
        return None
    M = Matrix(n, n, lambda i, j: primes[i] ^ primes[j])
    return M


def build_xor_plus_identity(primes, n):
    """M[i,j] = (p_i XOR p_j) + (1 اگه i=j)"""
    if len(primes) < n:
        return None
    M = Matrix(n, n, lambda i, j: (primes[i] ^ primes[j]) + (1 if i == j else 0))
    return M


def build_xor_diagonal_primes(primes, n):
    """M[i,j] = p_i XOR p_j  اگه i≠j، p_i اگه i=j (ترکیب با Smith)"""
    if len(primes) < n:
        return None
    M = Matrix(n, n, lambda i, j: primes[i] if i == j else (primes[i] ^ primes[j]))
    return M


def main():
    print("=" * 100)
    print("🎯 ماتریس XOR با اعداد اول — ایده‌ی کاملاً جدید")
    print("=" * 100)
    print("""
ماتریس XOR: M[i,j] = p_i XOR p_j  (بیت به بیت)
  مثلاً ۲×۲ با {2, 3}: [[0, 1], [1, 0]] → det = -1
  مثلاً ۳×۳ با {2, 3, 5}: 
    M = [[0, 1, 7], [1, 0, 6], [7, 6, 0]]
    det = 0 + 42 + 42 - 0 - 0 - 0 = 84 (مرکب)
""")
    
    # تولید پرایم‌ها
    primes = []
    p = 2
    while p < 50000:
        primes.append(p)
        p = nextprime(p)
    print(f"تعداد پرایم: {len(primes)}")
    
    # ====================
    # بخش ۱: ماتریس XOR ساده
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۱: ماتریس XOR ساده")
    print("=" * 100)
    
    xor_results = []
    
    for n in [2, 3, 4, 5, 6, 7]:
        print(f"\n📊 ماتریس XOR {n}×{n}:")
        prime_count = 0
        zero_count = 0
        composite_count = 0
        n_pos = 0
        n_neg = 0
        n_other = 0
        
        for start in range(30):
            if start + n > len(primes):
                break
            sub = primes[start:start + n]
            M = build_xor_matrix(sub, n)
            if M is None:
                continue
            
            det = int(M.det())
            abs_det = abs(det)
            
            if abs_det == 0:
                zero_count += 1
                continue
            
            is_p = isprime(abs_det) if abs_det >= 2 else False
            cls, _, _ = get_sin_class(det)
            
            if is_p:
                prime_count += 1
                if cls == 'POS':
                    n_pos += 1
                elif cls == 'NEG':
                    n_neg += 1
                else:
                    n_other += 1
            else:
                composite_count += 1
            
            if start < 10 or is_p:
                print(f"  {sub} → det = {det} {'✅P' if is_p else '❌C'} (mod 12 = {abs_det%12})")
        
        total = prime_count + composite_count + zero_count
        if total > 0:
            print(f"\n  خلاصه: {prime_count}P, {composite_count}C, {zero_count}Z (از {total})")
            if prime_count > 0:
                print(f"    POS: {n_pos}, NEG: {n_neg}, OTHER: {n_other}")
        
        xor_results.append({
            'n': n,
            'total': total,
            'prime_count': prime_count,
            'composite_count': composite_count,
            'zero_count': zero_count,
            'pos': n_pos, 'neg': n_neg, 'other': n_other,
        })
    
    # ====================
    # بخش ۲: XOR + Identity (همه درایه‌های قطری = ۱)
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۲: XOR + Identity")
    print("=" * 100)
    
    xor_plus_results = []
    
    for n in [2, 3, 4]:
        print(f"\n📊 ماتریس XOR+I {n}×{n}:")
        prime_count = 0
        zero_count = 0
        composite_count = 0
        
        for start in range(30):
            if start + n > len(primes):
                break
            sub = primes[start:start + n]
            M = build_xor_plus_identity(sub, n)
            if M is None:
                continue
            
            det = int(M.det())
            abs_det = abs(det)
            
            if abs_det == 0:
                zero_count += 1
                continue
            
            is_p = isprime(abs_det) if abs_det >= 2 else False
            
            if is_p:
                prime_count += 1
                print(f"  ✅ {sub} → det = {det}")
            else:
                composite_count += 1
                if start < 10:
                    print(f"  ❌ {sub} → det = {det}")
        
        total = prime_count + composite_count + zero_count
        print(f"\n  خلاصه: {prime_count}P, {composite_count}C, {zero_count}Z (از {total})")
        
        xor_plus_results.append({
            'n': n,
            'total': total,
            'prime_count': prime_count,
            'composite_count': composite_count,
            'zero_count': zero_count,
        })
    
    # ====================
    # بخش ۳: XOR + Smith (قطری = p_i)
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۳: XOR + Smith (قطری = p_i)")
    print("=" * 100)
    
    xor_smith_results = []
    
    for n in [2, 3, 4]:
        print(f"\n📊 ماتریس XOR+Smith {n}×{n}:")
        prime_count = 0
        zero_count = 0
        composite_count = 0
        n_pos = 0
        n_neg = 0
        
        for start in range(30):
            if start + n > len(primes):
                break
            sub = primes[start:start + n]
            M = build_xor_diagonal_primes(sub, n)
            if M is None:
                continue
            
            det = int(M.det())
            abs_det = abs(det)
            
            if abs_det == 0:
                zero_count += 1
                continue
            
            is_p = isprime(abs_det) if abs_det >= 2 else False
            cls, _, _ = get_sin_class(det)
            
            if is_p:
                prime_count += 1
                if cls == 'POS': n_pos += 1
                elif cls == 'NEG': n_neg += 1
                print(f"  ✅ {sub} → det = {det} (cls={cls})")
            else:
                composite_count += 1
                if start < 10:
                    print(f"  ❌ {sub} → det = {det}")
        
        total = prime_count + composite_count + zero_count
        print(f"\n  خلاصه: {prime_count}P, {composite_count}C, {zero_count}Z (از {total})")
        if prime_count > 0:
            print(f"    POS: {n_pos}, NEG: {n_neg}")
        
        xor_smith_results.append({
            'n': n,
            'total': total,
            'prime_count': prime_count,
            'composite_count': composite_count,
            'zero_count': zero_count,
            'pos': n_pos, 'neg': n_neg,
        })
    
    # ====================
    # خلاصه‌ی نهایی
    # ====================
    print("\n" + "=" * 100)
    print("📋 خلاصه‌ی کلی")
    print("=" * 100)
    
    print("\nماتریس XOR ساده:")
    print(f"  {'n':<5} {'کل':<10} {'اول':<10} {'مرکب':<10} {'صفر':<10} {'POS':<5} {'NEG':<5} {'OTHER':<5}")
    for r in xor_results:
        print(f"  {r['n']:<5} {r['total']:<10} {r['prime_count']:<10} {r['composite_count']:<10} {r['zero_count']:<10} {r['pos']:<5} {r['neg']:<5} {r['other']:<5}")
    
    print("\nماتریس XOR+Identity:")
    for r in xor_plus_results:
        print(f"  n={r['n']}: {r['prime_count']}P, {r['composite_count']}C, {r['zero_count']}Z (از {r['total']})")
    
    print("\nماتریس XOR+Smith:")
    for r in xor_smith_results:
        print(f"  n={r['n']}: {r['prime_count']}P, {r['composite_count']}C, {r['zero_count']}Z (از {r['total']})")
    
    # ذخیره
    output_path = '/home/z/my-project/download/sinus_method/xor_matrix_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'xor_simple': xor_results,
            'xor_plus_identity': xor_plus_results,
            'xor_plus_smith': xor_smith_results,
        }, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path}")


if __name__ == '__main__':
    main()
