#!/usr/bin/env python3
"""
نمایش ماتریس‌های Smith 4×4 که دترمینان اول می‌دهند
"""
import sys, math, json
sys.set_int_max_str_digits(500000)
from sympy import isprime, nextprime, Matrix, factorint


def main():
    primes = []
    p = 2
    while p < 50000:
        primes.append(p)
        p = nextprime(p)
    
    print("=" * 100)
    print("🎯 ماتریس‌های Smith 4×4 با دترمینان اول")
    print("=" * 100)
    print("فرمول: det = p₁·p₂·p₃·p₄ + p₂p₃p₄ + p₁p₃p₄ + p₁p₂p₄ + p₁p₂p₃")
    print("       = ∏p_i + Σ_i ∏_{j≠i} p_j")
    print()
    
    prime_smith_4x4 = []
    composite_smith_4x4 = []
    
    for start in range(500):
        if start + 4 > len(primes):
            break
        p1, p2, p3, p4 = primes[start], primes[start+1], primes[start+2], primes[start+3]
        
        # فرمول مستقیم
        primorial = p1 * p2 * p3 * p4
        sum_triples = p2*p3*p4 + p1*p3*p4 + p1*p2*p4 + p1*p2*p3
        det_val = primorial + sum_triples
        
        if isprime(det_val):
            prime_smith_4x4.append({
                'start': p1,
                'primes': [p1, p2, p3, p4],
                'det': det_val,
            })
        else:
            composite_smith_4x4.append({
                'start': p1,
                'primes': [p1, p2, p3, p4],
                'det': det_val,
            })
    
    print(f"تعداد ماتریس بررسی‌شده: ۵۰۰")
    print(f"  ✅ دترمینان اول: {len(prime_smith_4x4)} ({len(prime_smith_4x4)/500*100:.2f}%)")
    print(f"  ❌ دترمینان مرکب: {len(composite_smith_4x4)} ({len(composite_smith_4x4)/500*100:.2f}%)")
    
    print(f"\n📋 همه‌ی ماتریس‌های Smith 4×4 با دترمینان اول (نمایش ۲۰ مورد اول):")
    print(f"  {'#':<5} {'p_1':<8} {'p_2':<8} {'p_3':<8} {'p_4':<8} {'primorial':<15} {'sum_triples':<15} {'det (اول)'}")
    print(f"  " + "-" * 100)
    
    for i, r in enumerate(prime_smith_4x4[:20]):
        p1, p2, p3, p4 = r['primes']
        primorial = p1*p2*p3*p4
        sum_triples = p2*p3*p4 + p1*p3*p4 + p1*p2*p4 + p1*p2*p3
        print(f"  {i+1:<5} {p1:<8} {p2:<8} {p3:<8} {p4:<8} {primorial:<15} {sum_triples:<15} {r['det']}")
    
    # بررسی آماری: آیا این الگوی «۱۱٪» قابل‌تعمیم است؟
    print(f"\n📊 آمار در ۵۰۰ ماتریس:")
    print(f"  درصد اول: {len(prime_smith_4x4)/500*100:.2f}%")
    print(f"  میانگین اندازه‌ی دترمینان: {sum(r['det'] for r in prime_smith_4x4)//len(prime_smith_4x4):,}")
    print(f"  میانگین پ_۱ (شروع): {sum(r['primes'][0] for r in prime_smith_4x4)//len(prime_smith_4x4):,}")
    
    # مقایسه با چگالی اول‌های تصادفی
    avg_det = sum(r['det'] for r in prime_smith_4x4) // len(prime_smith_4x4)
    log_avg = math.log10(avg_det)
    expected_density = 1 / math.log(avg_det)
    
    print(f"\n  میانگین دترمینان‌های اول: {avg_det:,}")
    print(f"  log₁₀(میانگین): {log_avg:.2f}")
    print(f"  چگالی تصادفی اول‌ها (~۱/ln(n)): {expected_density*100:.4f}%")
    print(f"  درصد واقعی ما: {len(prime_smith_4x4)/500*100:.2f}%")
    print(f"  نسبت واقعی/تصادفی: {len(prime_smith_4x4)/500/expected_density:.2f}x")
    
    # تحلیل الگوی کلاس سینوس
    print(f"\n🌊 تحلیل کلاس سینوس دترمینان‌های اول:")
    n_pos = sum(1 for r in prime_smith_4x4 if r['det'] % 12 in (1, 5))
    n_neg = sum(1 for r in prime_smith_4x4 if r['det'] % 12 in (7, 11))
    n_other = sum(1 for r in prime_smith_4x4 if r['det'] % 12 not in (1, 5, 7, 11))
    print(f"  POS (mod 12 ∈ {{1,5}}): {n_pos}")
    print(f"  NEG (mod 12 ∈ {{7,11}}): {n_neg}")
    print(f"  OTHER: {n_other}")
    
    # ذخیره
    output_path = '/home/z/my-project/download/sinus_method/smith_4x4_prime_discoveries.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'total_checked': 500,
            'prime_count': len(prime_smith_4x4),
            'composite_count': len(composite_smith_4x4),
            'prime_percentage': len(prime_smith_4x4)/500*100,
            'random_expected_percentage': expected_density * 100,
            'ratio': len(prime_smith_4x4)/500/expected_density,
            'prime_matrices': prime_smith_4x4,
        }, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path}")


if __name__ == '__main__':
    main()
