#!/usr/bin/env python3
"""
گسترش تحلیل Hankel: آیا دترمینان‌های اول بیشتری پیدا می‌شوند؟
+ ایده‌ی جدید: ماتریس‌های circulant با اعداد اول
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


def build_hankel_matrix(primes, n):
    """H[i,j] = p[i+j]"""
    if len(primes) < 2*n - 1:
        return None
    M = Matrix(n, n, lambda i, j: primes[i + j])
    return M


def build_circulant_matrix(primes, n):
    """C[i,j] = a[(i-j) mod n]"""
    if len(primes) < n:
        return None
    M = Matrix(n, n, lambda i, j: primes[(i - j) % n])
    return M


def main():
    print("=" * 100)
    print("🚀 کشف جدید: ماتریس‌های Hankel بزرگ + ماتریس‌های Circulant")
    print("=" * 100)
    
    # تولید پرایم‌های بیشتر
    primes = []
    p = 2
    while p < 100000:
        primes.append(p)
        p = nextprime(p)
    print(f"تعداد پرایم: {len(primes)}")
    
    # ====================
    # بخش ۱: Hankel با ماتریس‌های بیشتر (تا ۱۰۰ ماتریس)
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۱: ماتریس‌های Hankel ۳×۳ (۱۰۰ ماتریس)")
    print("=" * 100)
    
    prime_hankel_3x3 = []
    
    for start in range(100):
        if start + 5 > len(primes):
            break
        sub_primes = primes[start:start + 5]
        H = build_hankel_matrix(sub_primes, 3)
        if H is None:
            continue
        
        det = int(H.det())
        abs_det = abs(det)
        is_p = isprime(abs_det) if abs_det >= 2 else False
        
        if is_p:
            cls, _, _ = get_sin_class(det)
            prime_hankel_3x3.append({
                'start': sub_primes[0],
                'primes': sub_primes,
                'det': det,
                'class': cls,
            })
            print(f"  ✅ شروع با {sub_primes[0]}: det = {det} (mod 12 = {det%12}, کلاس = {cls})")
            print(f"     پرایم‌ها: {sub_primes}")
        else:
            # فقط ۱۰ مورد اول
            if start < 10:
                print(f"  ❌ شروع با {sub_primes[0]}: det = {det}")
    
    print(f"\n🎯 Hankel ۳×۳: {len(prime_hankel_3x3)} ماتریس اول از ۱۰۰")
    
    # ====================
    # بخش ۲: Hankel 4×4
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۲: ماتریس‌های Hankel 4×4 (۱۰۰ ماتریس)")
    print("=" * 100)
    
    prime_hankel_4x4 = []
    
    for start in range(100):
        if start + 7 > len(primes):
            break
        sub_primes = primes[start:start + 7]
        H = build_hankel_matrix(sub_primes, 4)
        if H is None:
            continue
        
        det = int(H.det())
        abs_det = abs(det)
        is_p = isprime(abs_det) if abs_det >= 2 else False
        
        if is_p:
            cls, _, _ = get_sin_class(det)
            prime_hankel_4x4.append({
                'start': sub_primes[0],
                'primes': sub_primes,
                'det': det,
                'class': cls,
            })
            print(f"  ✅ شروع با {sub_primes[0]}: det = {det}")
        else:
            if start < 10:
                print(f"  ❌ شروع با {sub_primes[0]}: det = {det}")
    
    print(f"\n🎯 Hankel 4×4: {len(prime_hankel_4x4)} ماتریس اول از ۱۰۰")
    
    # ====================
    # بخش ۳: Hankel 5×5
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۳: ماتریس‌های Hankel 5×5 (۵۰ ماتریس)")
    print("=" * 100)
    
    prime_hankel_5x5 = []
    
    for start in range(50):
        if start + 9 > len(primes):
            break
        sub_primes = primes[start:start + 9]
        H = build_hankel_matrix(sub_primes, 5)
        if H is None:
            continue
        
        det = int(H.det())
        abs_det = abs(det)
        is_p = isprime(abs_det) if abs_det >= 2 else False
        
        if is_p:
            cls, _, _ = get_sin_class(det)
            prime_hankel_5x5.append({
                'start': sub_primes[0],
                'primes': sub_primes,
                'det': det,
                'class': cls,
            })
            print(f"  ✅ شروع با {sub_primes[0]}: det = {det}")
        else:
            if start < 10:
                print(f"  ❌ شروع با {sub_primes[0]}: det = {det}")
    
    print(f"\n🎯 Hankel 5×5: {len(prime_hankel_5x5)} ماتریس اول از ۵۰")
    
    # ====================
    # بخش ۴: ماتریس‌های Circulant (ایده‌ی کاملاً جدید!)
    # ====================
    print("\n" + "=" * 100)
    print("🎯 بخش ۴: ماتریس‌های Circulant با اعداد اول (ایده‌ی جدید)")
    print("=" * 100)
    print("""
ماتریس Circulant: C[i,j] = a[(i-j) mod n]
  مثلاً ۳×۳ با {p1, p2, p3}:
  C = [[p1, p3, p2],
       [p2, p1, p3],
       [p3, p2, p1]]
  
دترمینان circulant فرمول خاصی دارد:
  det(C) = ∏ (a0 + a1*ω + a2*ω^2 + ...)  که ω = ریشه‌ی nاُم واحد
""")
    
    prime_circulant = []
    
    for n in [2, 3, 4, 5]:
        print(f"\n📊 ماتریس‌های Circulant {n}×{n}:")
        for start in range(30):
            if start + n > len(primes):
                break
            sub_primes = primes[start:start + n]
            C = build_circulant_matrix(sub_primes, n)
            if C is None:
                continue
            
            det = int(C.det())
            abs_det = abs(det)
            is_p = isprime(abs_det) if abs_det >= 2 else False
            
            cls, _, _ = get_sin_class(det)
            
            type_str = "✅" if is_p else "❌"
            print(f"  {type_str} شروع با {sub_primes[0]}: {sub_primes} → det = {det} (mod 12 = {det%12}, کلاس = {cls})")
            
            if is_p:
                prime_circulant.append({
                    'n': n,
                    'start': sub_primes[0],
                    'primes': sub_primes,
                    'det': det,
                    'class': cls,
                })
        
        print()
    
    print(f"🎯 Circulant: {len(prime_circulant)} ماتریس اول")
    for r in prime_circulant:
        print(f"  {r['n']}×{r['n']} شروع با {r['start']}: det = {r['det']}")
    
    # ====================
    # بخش ۵: خلاصه‌ی نهایی
    # ====================
    print("\n" + "=" * 100)
    print("📊 خلاصه‌ی نهایی — کشفیات")
    print("=" * 100)
    
    print(f"""
جدول کشفیات:
  Hankel 3×3 (100 ماتریس):  {len(prime_hankel_3x3)} دترمینان اول
  Hankel 4×4 (100 ماتریس):  {len(prime_hankel_4x4)} دترمینان اول
  Hankel 5×5 (50 ماتریس):   {len(prime_hankel_5x5)} دترمینان اول
  Circulant (هر اندازه):    {len(prime_circulant)} دترمینان اول
""")
    
    if prime_hankel_3x3:
        print("📋 دترمینان‌های اول در Hankel 3×3:")
        for r in prime_hankel_3x3:
            print(f"  شروع با {r['start']}: {r['primes']} → det = {r['det']}")
    
    if prime_hankel_4x4:
        print("\n📋 دترمینان‌های اول در Hankel 4×4:")
        for r in prime_hankel_4x4:
            print(f"  شروع با {r['start']}: {r['primes']} → det = {r['det']}")
    
    if prime_hankel_5x5:
        print("\n📋 دترمینان‌های اول در Hankel 5×5:")
        for r in prime_hankel_5x5:
            print(f"  شروع با {r['start']}: {r['primes']} → det = {r['det']}")
    
    if prime_circulant:
        print("\n📋 دترمینان‌های اول در Circulant:")
        for r in prime_circulant:
            print(f"  {r['n']}×{r['n']} شروع با {r['start']}: {r['primes']} → det = {r['det']}")
    
    # ذخیره
    output_path = '/home/z/my-project/download/sinus_method/hankel_circulant_discovery.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'hankel_3x3_primes': prime_hankel_3x3,
            'hankel_4x4_primes': prime_hankel_4x4,
            'hankel_5x5_primes': prime_hankel_5x5,
            'circulant_primes': prime_circulant,
        }, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path}")


if __name__ == '__main__':
    main()
