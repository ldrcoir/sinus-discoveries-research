#!/usr/bin/env python3
"""
ماتریس Hadamard با ±p — نسخه‌ی پیشرفته
========================================
به‌جای ماتریس ساده با اعداد اول، ماتریس Hadamard با علامت‌های ±p بساز:
  H[i,j] = ±p_{i,j}  که در آن p_{i,j} اعداد اول هستند

ساختارهای بررسی‌شده:
  ۱) ماتریس با علامت متناوب: [[p1, -p2], [-p3, p4]]
  ۲) ماتریس Hadamard واقعی: H*H^T = n*I
  ۳) ماتریس با رابطه‌ی کرولنکر
"""
import sys, math, json
sys.set_int_max_str_digits(200000)
from sympy import isprime, nextprime, Matrix, factorint, Rational

def get_sin_class(n):
    if n == 0: return ('ZERO', 0.0, 0)
    r = n % 12
    if r in (1, 5): return ('POS', +0.5, r)
    elif r in (7, 11): return ('NEG', -0.5, r)
    elif r == 0: return ('ZERO', 0.0, r)
    elif r == 3: return ('UNIT', -1.0, r)
    elif r == 9: return ('UNIT', +1.0, r)
    elif r == 2: return ('IRR', +math.sqrt(3)/2, r)
    elif r == 10: return ('IRR', -math.sqrt(3)/2, r)
    elif r == 4: return ('IRR', +math.sqrt(3)/2, r)
    elif r == 8: return ('IRR', -math.sqrt(3)/2, r)
    return ('?', 0, r)


def show_matrix(M, name="M"):
    """نمایش ماتریس"""
    rows = M.shape[0]
    cols = M.shape[1]
    print(f"\n  {name} = ")
    for i in range(rows):
        row_str = "  | "
        for j in range(cols):
            v = int(M[i, j])
            row_str += f"{v:<8}"
        row_str += "|"
        print(row_str)


def analyze_hadamard_pattern1(primes, num_matrices=10):
    """
    ماتریس الگوی ۱: علامت متناوب چکمه‌ای
    [[p1, -p2], [-p3, p4]]
    det = p1*p4 - p2*p3 (همان ماتریس ساده ولی با علامت‌ها)
    
    اگه علامت‌ها را عوض کنیم:
    [[p1, p2], [p3, -p4]]  →  det = -p1*p4 - p2*p3
    [[p1, -p2], [-p3, -p4]]  →  det = -p1*p4 - p2*p3
    
    این‌ها فقط علامت دترمینان را تغییر می‌دهند.
    """
    print("\n" + "=" * 80)
    print("🎯 الگوی ۱: ماتریس با علامت متناوب چکمه‌ای")
    print("  [[p1, -p2], [-p3, p4]]  →  det = p1*p4 - p2*p3")
    print("  (همان مقدار ماتریس ساده، فقط علامت‌ها متفاوت)")
    print("=" * 80)
    
    results = []
    for i in range(min(num_matrices, len(primes) - 3)):
        p1, p2, p3, p4 = primes[i], primes[i+1], primes[i+2], primes[i+3]
        
        # ماتریس ساده
        M_simple = Matrix([[p1, p2], [p3, p4]])
        det_simple = int(M_simple.det())
        
        # ماتریس با علامت متناوب
        M_alt = Matrix([[p1, -p2], [-p3, p4]])
        det_alt = int(M_alt.det())
        
        # ماتریس با علامت معکوس
        M_neg = Matrix([[-p1, p2], [p3, -p4]])
        det_neg = int(M_neg.det())
        
        # ماتریس Hadamard-like
        M_hadamard = Matrix([[p1, p2], [p3, -p4]])
        det_hadamard = int(M_hadamard.det())
        
        # اول بودن دترمینان‌ها
        d_simple_p = isprime(abs(det_simple))
        d_alt_p = isprime(abs(det_alt))
        d_neg_p = isprime(abs(det_neg))
        d_hadamard_p = isprime(abs(det_hadamard))
        
        results.append({
            'idx': i + 1,
            'primes': [p1, p2, p3, p4],
            'simple': {'matrix': [[p1, p2], [p3, p4]], 'det': det_simple, 'is_prime': d_simple_p},
            'alternating': {'matrix': [[p1, -p2], [-p3, p4]], 'det': det_alt, 'is_prime': d_alt_p},
            'negated': {'matrix': [[-p1, p2], [p3, -p4]], 'det': det_neg, 'is_prime': d_neg_p},
            'hadamard_like': {'matrix': [[p1, p2], [p3, -p4]], 'det': det_hadamard, 'is_prime': d_hadamard_p},
        })
        
        print(f"\n  📊 ماتریس #{i+1} (پرایم‌ها: {p1}, {p2}, {p3}, {p4}):")
        print(f"    ساده     [[{p1},{p2}],[{p3},{p4}]]   det = {det_simple}{' ✅' if d_simple_p else ' ❌'}")
        print(f"    متناوب   [[{p1},-{p2}],[-{p3},{p4}]]  det = {det_alt}{' ✅' if d_alt_p else ' ❌'}")
        print(f"    معکوس    [[-{p1},{p2}],[{p3},-{p4}]]   det = {det_neg}{' ✅' if d_neg_p else ' ❌'}")
        print(f"    Hadamard [[{p1},{p2}],[{p3},-{p4}]]   det = {det_hadamard}{' ✅' if d_hadamard_p else ' ❌'}")
    
    # خلاصه
    print("\n" + "-" * 80)
    print("📊 خلاصه‌ی الگوی ۱:")
    n_total = len(results)
    print(f"  {'الگو':<15} {'تعداد اول':<12} {'درصد':<10}")
    print(f"  {'-'*40}")
    for pattern in ['simple', 'alternating', 'negated', 'hadamard_like']:
        count = sum(1 for r in results if r[pattern]['is_prime'])
        print(f"  {pattern:<15} {count}/{n_total}      {count/n_total*100:.1f}%")
    
    return results


def analyze_hadamard_true(primes, num_matrices=20):
    """
    ماتریس Hadamard واقعی: H*H^T = n*I
    برای ۲×۲: H = [[a, b], [b, -a]]  →  H*H^T = (a²+b²)*I
    
    اگه a و b اول باشند چه؟
    """
    print("\n" + "=" * 80)
    print("🎯 الگوی ۲: ماتریس Hadamard واقعی ۲×۲")
    print("  H = [[a, b], [b, -a]]  →  H*H^T = (a² + b²)*I")
    print("  det(H) = -2*a*b (نمی‌تواند اول باشد، چون بر ۲ بخش‌پذیر است)")
    print("=" * 80)
    
    results = []
    for i in range(min(num_matrices, len(primes) - 1)):
        a = primes[i]
        b = primes[i+1]
        
        H = Matrix([[a, b], [b, -a]])
        det = int(H.det())
        
        # H*H^T باید برابر (a²+b²)*I باشد
        HHT = H * H.T
        expected = a*a + b*b
        
        # بررسی
        is_hadamard = (int(HHT[0, 0]) == expected and int(HHT[1, 1]) == expected 
                      and int(HHT[0, 1]) == 0 and int(HHT[1, 0]) == 0)
        
        # اول بودن دترمینان (همیشه بر ۲ بخش‌پذیر)
        is_prime_det = isprime(abs(det))
        
        # اول بودن (a²+b²)
        sum_sq = a*a + b*b
        is_prime_sum_sq = isprime(sum_sq)
        
        # کلاس سینوس dترمینان
        cls, _, _ = get_sin_class(det)
        
        results.append({
            'idx': i + 1,
            'a': a, 'b': b,
            'det': det,
            'a2_b2': sum_sq,
            'is_prime_det': is_prime_det,
            'is_prime_a2_b2': is_prime_sum_sq,
            'is_hadamard': is_hadamard,
        })
        
        print(f"\n  ماتریس #{i+1}: H = [[{a}, {b}], [{b}, -{a}]]")
        print(f"    det(H) = {det}")
        print(f"    a² + b² = {a}² + {b}² = {sum_sq}")
        print(f"    اول؟ {'✅' if is_prime_det else '❌'}")
        print(f"    a²+b² اول؟ {'✅' if is_prime_sum_sq else '❌'}")
        print(f"    Hadamard؟ {'✅' if is_hadamard else '❌'}")
    
    # خلاصه
    print("\n" + "-" * 80)
    print("📊 خلاصه‌ی الگوی Hadamard:")
    n_total = len(results)
    n_prime_det = sum(1 for r in results if r['is_prime_det'])
    n_prime_a2b2 = sum(1 for r in results if r['is_prime_a2_b2'])
    print(f"  det اول: {n_prime_det}/{n_total} ({n_prime_det/n_total*100:.1f}%)")
    print(f"  a²+b² اول: {n_prime_a2b2}/{n_total} ({n_prime_a2b2/n_total*100:.1f}%)")
    
    return results


def analyze_3x3_hadamard(primes, num_matrices=10):
    """
    ماتریس Hadamard ۳×۳ — از منابع خاص
    ساختار Sylvester: H_2 ⊗ H_2 = H_4 (نه ۳×۳)
    ولی ۳×۳ Hadamard وجود ندارد (مرتبه‌ی ۱, ۲ یا مضرب ۴)
    
    به‌جای آن: ماتریس ۳×۳ با علامت‌های خاص
    """
    print("\n" + "=" * 80)
    print("🎯 الگوی ۳: ماتریس ۳×۳ با علامت‌های Hadamard-like")
    print("=" * 80)
    
    # ۳×۳ با علامت‌های متناوب
    results = []
    for i in range(min(num_matrices, len(primes) - 8)):
        ps = primes[i:i+9]
        # ماتریس با علامت چکمه‌ای
        M = Matrix(3, 3, [
            ps[0], -ps[1], ps[2],
            -ps[3], ps[4], -ps[5],
            ps[6], -ps[7], ps[8]
        ])
        det = int(M.det())
        is_p = isprime(abs(det))
        cls, _, _ = get_sin_class(det)
        
        results.append({
            'idx': i + 1,
            'primes': ps,
            'det': det,
            'is_prime': is_p,
            'class': cls,
        })
        
        print(f"  ماتریس #{i+1}: شروع با {ps[0]}, det = {det}, اول؟ {'✅' if is_p else '❌'}, کلاس = {cls}")
    
    n_total = len(results)
    n_prime = sum(1 for r in results if r['is_prime'])
    print(f"\n  خلاصه: {n_prime}/{n_total} ({n_prime/n_total*100:.1f}%) اول")
    
    return results


def main():
    print("=" * 80)
    print("🔢 ماتریس Hadamard با اعداد اول")
    print("=" * 80)
    
    # تولید پرایم‌ها
    print("\n⚙️  تولید پرایم‌ها...")
    primes = []
    p = 5
    while p < 5000:
        primes.append(p)
        p = nextprime(p)
    print(f"   تعداد پرایم: {len(primes)}")
    
    # ۱) الگوی ۱: علامت متناوب
    results1 = analyze_hadamard_pattern1(primes, num_matrices=15)
    
    # ۲) الگوی ۲: Hadamard واقعی
    results2 = analyze_hadamard_true(primes, num_matrices=30)
    
    # ۳) الگوی ۳: ۳×۳ با علامت‌های Hadamard-like
    results3 = analyze_3x3_hadamard(primes, num_matrices=20)
    
    # ذخیره
    print("\n" + "=" * 80)
    print("💾 ذخیره نتایج ...")
    print("=" * 80)
    output_path = '/home/z/my-project/download/sinus_method/hadamard_matrices_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'pattern1_alternating': results1,
            'pattern2_true_hadamard': results2,
            'pattern3_hadamard_like_3x3': results3,
        }, f, indent=2, ensure_ascii=False, default=str)
    print(f"💾 ذخیره شد: {output_path}")
    
    print("\n" + "=" * 80)
    print("✅ تحلیل کامل شد!")
    print("=" * 80)


if __name__ == '__main__':
    main()
