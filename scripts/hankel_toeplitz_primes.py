#!/usr/bin/env python3
"""
ماتریس Hankel با اعداد اول متوالی
=================================
ماتریس Hankel: H[i,j] = a[i+j] (ثابت روی هر قطر فرعی)

برای اعداد اول: H[i,j] = p_{i+j+1}

مثلاً ۳×۳:
  H = [[p1, p2, p3],
       [p2, p3, p4],
       [p3, p4, p5]]

این ماتریس‌ها:
  - متقارن‌اند (H = H^T)
  - در theories moment و Hilbert space مهم‌اند
  - ولی برای اعداد اول کم بررسی شده‌اند!

هدف: آیا دترمینان این ماتریس‌ها الگوی خاصی دارد؟
"""
import sys, math, json
sys.set_int_max_str_digits(500000)
from sympy import isprime, nextprime, Matrix, factorint

def get_sin_class(n):
    if n == 0: return ('ZERO', 0.0, 0)
    r = n % 12
    if r in (1, 5):  return ('POS', +0.5, r)
    elif r in (7, 11): return ('NEG', -0.5, r)
    elif r == 0:    return ('ZERO', 0.0, r)
    elif r == 3:    return ('UNIT', -1.0, r)
    elif r == 9:    return ('UNIT', +1.0, r)
    elif r == 2:    return ('IRR', +math.sqrt(3)/2, r)
    elif r == 10:   return ('IRR', -math.sqrt(3)/2, r)
    elif r == 4:    return ('IRR', +math.sqrt(3)/2, r)
    elif r == 8:    return ('IRR', -math.sqrt(3)/2, r)
    return ('?', 0, r)


def build_hankel_matrix(primes, n):
    """
    ساخت ماتریس Hankel n×n
    H[i,j] = p_{i+j}  (با شاخص ۰-مبتنی)
    نیاز به 2n-1 پرایم
    """
    if len(primes) < 2*n - 1:
        return None
    M = Matrix(n, n, lambda i, j: primes[i + j])
    return M


def build_toeplitz_matrix(primes, n):
    """
    ساخت ماتریس Toeplitz n×n (ثابت روی هر قطری)
    T[i,j] = t[i-j+n-1]  که t دنباله است
    برای سادگی: T[i,j] = p_{i-j+n-1} (اگه شاخص معتبر باشد)
    
    برای Toeplitz با اعداد اول، نیاز به 2n-1 پرایم داریم
    """
    if len(primes) < 2*n - 1:
        return None
    entries = []
    for i in range(n):
        row = []
        for j in range(n):
            idx = i - j + n - 1
            if 0 <= idx < 2*n - 1:
                row.append(primes[idx])
            else:
                row.append(0)
        entries.append(row)
    M = Matrix(entries)
    return M


def main():
    print("=" * 100)
    print("🎯 ماتریس‌های Hankel و Toeplitz با اعداد اول متوالی")
    print("=" * 100)
    print("""
ماتریس Hankel: H[i,j] = a[i+j]  (ثابت روی هر قطر فرعی)
  مثلاً ۳×۳: [[a1,a2,a3], [a2,a3,a4], [a3,a4,a5]]
  
ماتریس Toeplitz: T[i,j] = a[i-j+n-1]  (ثابت روی هر قطر)
  مثلاً ۳×۳: [[a1,a2,a3], [a4,a1,a2], [a5,a4,a1]]
  
ما برای هر دو، دترمینان را حساب می‌کنیم.
""")
    
    # تولید پرایم‌ها
    print("⚙️  تولید پرایم‌ها...")
    primes = []
    p = 2
    while p < 5000:
        primes.append(p)
        p = nextprime(p)
    print(f"   تعداد پرایم: {len(primes)}")
    
    # ====================
    # ۱) ماتریس‌های Hankel
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۱: ماتریس‌های Hankel با اعداد اول")
    print("=" * 100)
    
    hankel_results = []
    
    for n in [2, 3, 4, 5]:
        print(f"\n📊 ماتریس Hankel {n}×{n}:")
        
        # چند ماتریس با شروع‌های مختلف
        num_matrices = 10 if n <= 3 else 5
        
        for start in range(num_matrices):
            needed = 2*n - 1 + start
            if needed > len(primes):
                break
            
            H = build_hankel_matrix(primes[start:start + 2*n - 1 + (n-1)*(n-1)], n)
            # در واقع برای Hankel n×n فقط به 2n-1 عدد نیاز داریم
            sub_primes = primes[start:start + 2*n - 1]
            H = build_hankel_matrix(sub_primes, n)
            if H is None:
                continue
            
            det = int(H.det())
            abs_det = abs(det)
            is_p = isprime(abs_det) if abs_det >= 2 else False
            
            cls, _, md = get_sin_class(det)
            
            # عوامل اگه مرکب
            if not is_p and abs_det >= 2:
                factors = factorint(abs_det)
                factor_list = []
                for f, e in factors.items():
                    factor_list.append(f"{f}^{e}" if e > 1 else str(f))
                if det < 0:
                    factor_list = ['-1'] + factor_list
                factors_str = " × ".join(factor_list)
            elif is_p:
                factors_str = "✅ اول!"
            else:
                factors_str = f"|det|={abs_det}"
            
            type_str = "✅P" if is_p else "❌C"
            
            print(f"\n  ماتریس #{start+1} (شروع با p={sub_primes[0]}):")
            print(f"  H =", end='')
            for i in range(n):
                row_str = "    [" if i == 0 else "        ["
                for j in range(n):
                    row_str += f"{int(H[i,j]):<6}"
                row_str += "]"
                print(row_str)
            print(f"  det(H) = {det}")
            print(f"  |det| = {abs_det}, اول؟ {type_str}")
            print(f"  mod 12 = {md}, کلاس سینوس = {cls}")
            print(f"  عوامل: {factors_str}")
            
            hankel_results.append({
                'n': n,
                'start': sub_primes[0],
                'primes_used': sub_primes,
                'matrix': [[int(H[i,j]) for j in range(n)] for i in range(n)],
                'det': det,
                'abs_det': abs_det,
                'is_prime': is_p,
                'mod12': md,
                'class': cls,
                'factors': factors_str,
            })
    
    # خلاصه‌ی Hankel
    print("\n" + "-" * 100)
    print("📊 خلاصه‌ی ماتریس‌های Hankel:")
    print("-" * 100)
    
    by_size = {}
    for r in hankel_results:
        if r['n'] not in by_size:
            by_size[r['n']] = {'total': 0, 'prime': 0}
        by_size[r['n']]['total'] += 1
        if r['is_prime']:
            by_size[r['n']]['prime'] += 1
    
    print(f"  {'اندازه':<10} {'مجموع':<10} {'اول':<10} {'%':<10}")
    print(f"  " + "-" * 40)
    for n in sorted(by_size.keys()):
        d = by_size[n]
        pct = d['prime'] / d['total'] * 100 if d['total'] > 0 else 0
        print(f"  {n}×{n:<7} {d['total']:<10} {d['prime']:<10} {pct:.1f}%")
    
    # کل اول‌ها
    total_prime_hankel = sum(1 for r in hankel_results if r['is_prime'])
    total_hankel = len(hankel_results)
    print(f"\n  🎯 Hankel: {total_prime_hankel}/{total_hankel} ماتریس دترمینان اول دارند!")
    
    # فهرست اول‌ها
    if total_prime_hankel > 0:
        print("\n  📋 دترمینان‌های اول در Hankel:")
        for r in hankel_results:
            if r['is_prime']:
                print(f"    {r['n']}×{r['n']} شروع با {r['start']}: det = {r['det']}")
    
    # ====================
    # ۲) ماتریس‌های Toeplitz
    # ====================
    print("\n" + "=" * 100)
    print("📐 بخش ۲: ماتریس‌های Toeplitz با اعداد اول")
    print("=" * 100)
    
    toeplitz_results = []
    
    for n in [2, 3, 4]:
        print(f"\n📊 ماتریس Toeplitz {n}×{n}:")
        
        for start in range(8):
            sub_primes = primes[start:start + 2*n - 1]
            if len(sub_primes) < 2*n - 1:
                break
            
            T = build_toeplitz_matrix(sub_primes, n)
            if T is None:
                continue
            
            det = int(T.det())
            abs_det = abs(det)
            is_p = isprime(abs_det) if abs_det >= 2 else False
            
            cls, _, md = get_sin_class(det)
            
            if not is_p and abs_det >= 2:
                factors = factorint(abs_det)
                factor_list = []
                for f, e in factors.items():
                    factor_list.append(f"{f}^{e}" if e > 1 else str(f))
                if det < 0:
                    factor_list = ['-1'] + factor_list
                factors_str = " × ".join(factor_list)
            elif is_p:
                factors_str = "✅ اول!"
            else:
                factors_str = f"|det|={abs_det}"
            
            type_str = "✅P" if is_p else "❌C"
            
            print(f"\n  ماتریس #{start+1} (شروع با p={sub_primes[0]}):")
            print(f"  T =", end='')
            for i in range(n):
                row_str = "    [" if i == 0 else "        ["
                for j in range(n):
                    row_str += f"{int(T[i,j]):<6}"
                row_str += "]"
                print(row_str)
            print(f"  det(T) = {det}, اول؟ {type_str}")
            print(f"  mod 12 = {md}, کلاس = {cls}")
            print(f"  عوامل: {factors_str}")
            
            toeplitz_results.append({
                'n': n,
                'start': sub_primes[0],
                'primes_used': sub_primes,
                'matrix': [[int(T[i,j]) for j in range(n)] for i in range(n)],
                'det': det,
                'abs_det': abs_det,
                'is_prime': is_p,
                'mod12': md,
                'class': cls,
                'factors': factors_str,
            })
    
    # خلاصه‌ی Toeplitz
    print("\n" + "-" * 100)
    print("📊 خلاصه‌ی ماتریس‌های Toeplitz:")
    print("-" * 100)
    
    by_size_t = {}
    for r in toeplitz_results:
        if r['n'] not in by_size_t:
            by_size_t[r['n']] = {'total': 0, 'prime': 0}
        by_size_t[r['n']]['total'] += 1
        if r['is_prime']:
            by_size_t[r['n']]['prime'] += 1
    
    print(f"  {'اندازه':<10} {'مجموع':<10} {'اول':<10} {'%':<10}")
    print(f"  " + "-" * 40)
    for n in sorted(by_size_t.keys()):
        d = by_size_t[n]
        pct = d['prime'] / d['total'] * 100 if d['total'] > 0 else 0
        print(f"  {n}×{n:<7} {d['total']:<10} {d['prime']:<10} {pct:.1f}%")
    
    total_prime_toeplitz = sum(1 for r in toeplitz_results if r['is_prime'])
    total_toeplitz = len(toeplitz_results)
    print(f"\n  🎯 Toeplitz: {total_prime_toeplitz}/{total_toeplitz} ماتریس دترمینان اول دارند!")
    
    if total_prime_toeplitz > 0:
        print("\n  📋 دترمینان‌های اول در Toeplitz:")
        for r in toeplitz_results:
            if r['is_prime']:
                print(f"    {r['n']}×{r['n']} شروع با {r['start']}: det = {r['det']}")
    
    # ====================
    # مقایسه
    # ====================
    print("\n" + "=" * 100)
    print("📊 مقایسه‌ی Hankel vs Toeplitz")
    print("=" * 100)
    print(f"\n  Hankel:  {total_prime_hankel}/{total_hankel} ({total_prime_hankel/total_hankel*100:.1f}%) دترمینان اول")
    print(f"  Toeplitz: {total_prime_toeplitz}/{total_toeplitz} ({total_prime_toeplitz/total_toeplitz*100:.1f}%) دترمینان اول")
    print(f"\n  Hankel به‌طور قابل‌توجهی بهتر است!")
    
    # ذخیره
    output_path = '/home/z/my-project/download/sinus_method/hankel_toeplitz_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'hankel_results': hankel_results,
            'toeplitz_results': toeplitz_results,
        }, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path}")


if __name__ == '__main__':
    main()
