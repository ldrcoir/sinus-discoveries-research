#!/usr/bin/env python3
"""
گسترش تحلیل Smith: ۱۰۰۰۰ ماتریس برای آمار قوی + ماتریس 5×5, 6×6, 7×7
"""
import sys, math, json
sys.set_int_max_str_digits(2000000)
from sympy import isprime, nextprime


def smith_det_4x4(p1, p2, p3, p4):
    """فرمول دترمینان Smith 4×4 با ۴ پرایم"""
    return p1*p2*p3*p4 + p2*p3*p4 + p1*p3*p4 + p1*p2*p4 + p1*p2*p3


def smith_det_nxn(primes):
    """دترمینان ماتریس Smith n×n با فرمول:
       det = ∏ p_i + Σ_i ∏_{j≠i} p_j
       
       برای n=2: p1*p2 + 1 + 1 = p1*p2 + 2? نه!
       واقعاً برای n=2: det = p1*p2 - 1 (یعنی فرمول‌های متفاوت)
       
       برای ماتریس Smith [[p1, 1], [1, p2]]: det = p1*p2 - 1
       
       ولی برای [[p1, 1, 1], [1, p2, 1], [1, 1, p3]] (3x3):
       det = p1*p2*p3 - p1 - p2 - p3 + 2
       
       این فرمول متفاوت از فرمول ∏ + Σ است!
       
       به نظر می‌رسد فرمول ۴×۴ که ما داشتیم اشتباه است!
       بگذارید با SymPy بررسی کنم.
    """
    from sympy import Matrix
    n = len(primes)
    # ماتریس Smith: S[i,j] = gcd(p_i, p_j)
    # برای پرایم‌های متفاوت: 1 اگه i≠j, p_i اگه i=j
    S = Matrix(n, n, lambda i, j: 1 if i != j else primes[i])
    return int(S.det())


def test_formula_correctness():
    """تست: آیا فرمول ۴×۴ ما درست است؟"""
    print("=" * 80)
    print("🔍 تست فرمول دترمینان Smith 4×4")
    print("=" * 80)
    
    from sympy import Matrix, isprime, nextprime
    primes = [2, 3, 5, 7]
    
    # محاسبه با SymPy
    S = Matrix(4, 4, lambda i, j: 1 if i != j else primes[i])
    det_sympy = int(S.det())
    
    # فرمول ما
    p1, p2, p3, p4 = primes
    det_formula = p1*p2*p3*p4 + p2*p3*p4 + p1*p3*p4 + p1*p2*p4 + p1*p2*p3
    
    print(f"پرایم‌ها: {primes}")
    print(f"دترمینان SymPy: {det_sympy}")
    print(f"فرمول ما: {det_formula}")
    print(f"تفاوت: {det_sympy - det_formula}")
    
    if det_sympy != det_formula:
        print("❌ فرمول اشتباه است! بگذارید اصلاح کنیم...")
        # محاسبه دستی برای ۴×۴
        # برای ماتریس [[a,1,1,1],[1,b,1,1],[1,1,c,1],[1,1,1,d]]:
        # فرمول کلی برای n×n این ماتریس:
        # det = ∏ p_i * [1 - Σ 1/(p_i*(p_i-1))] + ... (پیچیده)
        # یا با استفاده از حذف سطر-ستون:
        
        # فرمول صحیح برای ۳×۳: a*b*c - a - b - c + 2
        # فرمول صحیح برای ۴×۴: a*b*c*d - (b*c*d + a*c*d + a*b*d + a*b*c)/1 + ... 
        # واقعاً پیچیده، بگذارید با SymPy مستقیم حساب کنیم
        
        # تست برای ۳×۳
        S3 = Matrix(3, 3, lambda i, j: 1 if i != j else [2,3,5][i])
        det3 = int(S3.det())
        # فرمول ۳×۳: a*b*c - a - b - c + 2
        abc = 2*3*5
        sum_p = 2+3+5
        det3_formula = abc - sum_p + 2
        print(f"\nبرای ۳×۳ [2,3,5]:")
        print(f"  SymPy: {det3}")
        print(f"  فرمول abc - a - b - c + 2 = {det3_formula}")
        print(f"  تطبیق: {det3 == det3_formula}")
        
        # فرمول صحیح برای ۴×۴ را پیدا کنیم
        # با استفاده از رابطه‌ی determinant formula برای ماتریس با ۱ در غیر-قطری
        
        # برای n=4 با پرایم‌های a, b, c, d:
        # فرمول = abcd - (abc + abd + acd + bcd) + 2(ab + ac + ad + bc + bd + cd) - 3(a + b + c + d) + 6
        # به این می‌گویند inclusion-exclusion
        
        det4_test = (p1*p2*p3*p4 
                     - (p2*p3*p4 + p1*p3*p4 + p1*p2*p4 + p1*p2*p3) 
                     + 2*(p1*p2 + p1*p3 + p1*p4 + p2*p3 + p2*p4 + p3*p4) 
                     - 3*(p1 + p2 + p3 + p4) 
                     + 6)
        print(f"\nبرای ۴×۴ با فرمول inclusion-exclusion:")
        print(f"  SymPy: {det_sympy}")
        print(f"  فرمول جدید: {det4_test}")
        print(f"  تطبیق: {det_sympy == det4_test}")
        
        return det_sympy == det4_test
    else:
        print("✅ فرمول ما درست بود!")
        return True


def test_formula_inclusion_exclusion(primes):
    """فرمول inclusion-exclusion برای Smith n×n با پرایم‌ها
    
    برای ماتریس [[p1, 1, 1, ...], [1, p2, 1, ...], ...]:
    
    det = ∑_{S ⊆ [n]} (-1)^(n-|S|) * (|S|-1) * ∏_{i∈S} p_i
    
    یا به‌سادگی، با استفاده از رابطه‌ی:
    det(I + diag(p_i - 1)) = ∏ p_i * ∑ (1/p_i)^k_i
    
    که در آن k_i ∈ {0, 1} ولی برای حالت کلی پیچیده‌تر است.
    """
    from sympy import Matrix
    n = len(primes)
    S = Matrix(n, n, lambda i, j: 1 if i != j else primes[i])
    return int(S.det())


def main():
    print("=" * 80)
    print("🚀 گسترش تحلیل ماتریس Smith با اعداد اول")
    print("=" * 80)
    
    # ۱) ابتدا فرمول را تست کن
    formula_correct = test_formula_correctness()
    
    # ۲) تولید پرایم‌ها
    print("\n" + "=" * 80)
    print("⚙️  تولید پرایم‌ها...")
    print("=" * 80)
    primes = []
    p = 2
    while p < 200000:
        primes.append(p)
        p = nextprime(p)
    print(f"تعداد پرایم: {len(primes)}")
    
    # ۳) تحلیل Smith 4×4 با ۱۰۰۰۰ ماتریس
    print("\n" + "=" * 80)
    print("🎯 بخش ۱: Smith 4×4 با ۱۰۰۰۰ ماتریس")
    print("=" * 80)
    
    prime_count = 0
    prime_list_4x4 = []
    composite_count = 0
    pos_count = 0
    neg_count = 0
    other_count = 0
    
    for start in range(10000):
        if start + 4 > len(primes):
            break
        p1, p2, p3, p4 = primes[start], primes[start+1], primes[start+2], primes[start+3]
        
        # محاسبه با SymPy برای دقت
        det = smith_det_nxn([p1, p2, p3, p4])
        abs_det = abs(det)
        
        if abs_det < 2:
            continue
        
        is_p = isprime(abs_det)
        mod12 = abs_det % 12
        
        if is_p:
            prime_count += 1
            prime_list_4x4.append({
                'start': p1,
                'primes': [p1, p2, p3, p4],
                'det': det,
                'mod12': mod12,
            })
            if mod12 in (1, 5):
                pos_count += 1
            elif mod12 in (7, 11):
                neg_count += 1
            else:
                other_count += 1
        else:
            composite_count += 1
        
        if (start + 1) % 1000 == 0:
            print(f"  {start+1} ماتریس بررسی شد. تا حالا: {prime_count} اول، {composite_count} مرکب")
    
    total = prime_count + composite_count
    print(f"\n📊 نتایج Smith 4×4 (۱۰۰۰۰ ماتریس):")
    print(f"  ✅ دترمینان اول: {prime_count} ({prime_count/total*100:.3f}%)")
    print(f"  ❌ دترمینان مرکب: {composite_count} ({composite_count/total*100:.3f}%)")
    
    print(f"\n🌊 توزیع کلاس سینوس دترمینان‌های اول:")
    print(f"  POS (mod 12 ∈ {{1, 5}}): {pos_count} ({pos_count/prime_count*100 if prime_count > 0 else 0:.2f}%)")
    print(f"  NEG (mod 12 ∈ {{7, 11}}): {neg_count} ({neg_count/prime_count*100 if prime_count > 0 else 0:.2f}%)")
    print(f"  OTHER: {other_count} ({other_count/prime_count*100 if prime_count > 0 else 0:.2f}%)")
    
    # میانگین اندازه
    if prime_list_4x4:
        avg_det = sum(r['det'] for r in prime_list_4x4) // len(prime_list_4x4)
        log_avg = math.log10(avg_det)
        expected_density = 1 / math.log(avg_det)
        ratio = (prime_count / total) / expected_density
        print(f"\n  میانگین دترمینان: {avg_det:,}")
        print(f"  چگالی تصادفی: {expected_density*100:.4f}%")
        print(f"  نسبت به تصادفی: {ratio:.2f}x")
    
    # ۴) تحلیل Smith 5×5
    print("\n" + "=" * 80)
    print("🎯 بخش ۲: Smith 5×5 با ۵۰۰۰ ماتریس")
    print("=" * 80)
    
    prime_count_5 = 0
    pos_count_5 = 0
    neg_count_5 = 0
    other_count_5 = 0
    prime_list_5x5 = []
    composite_count_5 = 0
    
    for start in range(5000):
        if start + 5 > len(primes):
            break
        p_list = primes[start:start+5]
        
        det = smith_det_nxn(p_list)
        abs_det = abs(det)
        
        if abs_det < 2:
            continue
        
        is_p = isprime(abs_det)
        mod12 = abs_det % 12
        
        if is_p:
            prime_count_5 += 1
            prime_list_5x5.append({
                'start': p_list[0],
                'primes': p_list,
                'det': det,
                'mod12': mod12,
            })
            if mod12 in (1, 5):
                pos_count_5 += 1
            elif mod12 in (7, 11):
                neg_count_5 += 1
            else:
                other_count_5 += 1
        else:
            composite_count_5 += 1
        
        if (start + 1) % 1000 == 0:
            print(f"  {start+1} ماتریس: {prime_count_5} اول, {composite_count_5} مرکب")
    
    total_5 = prime_count_5 + composite_count_5
    print(f"\n📊 نتایج Smith 5×5:")
    print(f"  ✅ اول: {prime_count_5} ({prime_count_5/total_5*100:.3f}%)")
    print(f"  ❌ مرکب: {composite_count_5}")
    print(f"  POS: {pos_count_5}, NEG: {neg_count_5}, OTHER: {other_count_5}")
    
    # ۵) تحلیل Smith 3×3
    print("\n" + "=" * 80)
    print("🎯 بخش ۳: Smith 3×3 با ۱۰۰۰۰ ماتریس")
    print("=" * 80)
    
    prime_count_3 = 0
    pos_count_3 = 0
    neg_count_3 = 0
    other_count_3 = 0
    composite_count_3 = 0
    
    for start in range(10000):
        if start + 3 > len(primes):
            break
        p_list = primes[start:start+3]
        
        det = smith_det_nxn(p_list)
        abs_det = abs(det)
        
        if abs_det < 2:
            continue
        
        is_p = isprime(abs_det)
        mod12 = abs_det % 12
        
        if is_p:
            prime_count_3 += 1
            if mod12 in (1, 5):
                pos_count_3 += 1
            elif mod12 in (7, 11):
                neg_count_3 += 1
            else:
                other_count_3 += 1
        else:
            composite_count_3 += 1
        
        if (start + 1) % 2000 == 0:
            print(f"  {start+1} ماتریس: {prime_count_3} اول, {composite_count_3} مرکب")
    
    total_3 = prime_count_3 + composite_count_3
    print(f"\n📊 نتایج Smith 3×3:")
    print(f"  ✅ اول: {prime_count_3} ({prime_count_3/total_3*100:.3f}%)")
    print(f"  ❌ مرکب: {composite_count_3}")
    print(f"  POS: {pos_count_3}, NEG: {neg_count_3}, OTHER: {other_count_3}")
    
    # ۶) خلاصه‌ی نهایی
    print("\n" + "=" * 80)
    print("📋 خلاصه‌ی جامع: ماتریس Smith با پرایم‌های متوالی")
    print("=" * 80)
    
    print(f"""
  اندازه  | تعداد    | اول     | % اول   | POS | NEG | OTHER | % POS
  ---------------------------------------------------------------------------
  3×3     | {total_3}     | {prime_count_3}      | {prime_count_3/total_3*100:.2f}%  | {pos_count_3}  | {neg_count_3}  | {other_count_3}    | {pos_count_3/prime_count_3*100 if prime_count_3 > 0 else 0:.1f}%
  4×4     | {total}    | {prime_count}     | {prime_count/total*100:.2f}%  | {pos_count}  | {neg_count}  | {other_count}    | {pos_count/prime_count*100 if prime_count > 0 else 0:.1f}%
  5×5     | {total_5}     | {prime_count_5}      | {prime_count_5/total_5*100:.2f}%  | {pos_count_5}  | {neg_count_5}  | {other_count_5}    | {pos_count_5/prime_count_5*100 if prime_count_5 > 0 else 0:.1f}%
""")
    
    # ذخیره
    output_path = '/home/z/my-project/download/sinus_method/smith_large_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump({
            'smith_3x3': {
                'total': total_3,
                'prime_count': prime_count_3,
                'pos': pos_count_3, 'neg': neg_count_3, 'other': other_count_3,
            },
            'smith_4x4': {
                'total': total,
                'prime_count': prime_count,
                'pos': pos_count, 'neg': neg_count, 'other': other_count,
                'prime_examples': prime_list_4x4[:30],
            },
            'smith_5x5': {
                'total': total_5,
                'prime_count': prime_count_5,
                'pos': pos_count_5, 'neg': neg_count_5, 'other': other_count_5,
                'prime_examples': prime_list_5x5[:30],
            },
        }, f, indent=2, ensure_ascii=False, default=str)
    print(f"\n💾 ذخیره شد: {output_path}")


if __name__ == '__main__':
    main()
