#!/usr/bin/env python3
"""
طراحی فایل توزیع‌شده‌ی فاکتورها — Distributed Factor Files
============================================================
به‌جای دیتابیس یکپارچه:
  - هر فایل: یک بازه‌ی مشخص (مثلاً اعداد 1000 تا 2000)
  - ایندکس مرکزی: فقط آدرس فایل + رنج
  - جست‌وجو: O(log n) به فایل درست می‌رود

ساختار:
  factors/
    index.json          — ایندکس مرکزی
    range_0000_0999.json
    range_1000_1999.json
    range_2000_2999.json
    ...

هر فایل range:
  {
    "range_start": 0,
    "range_end": 999,
    "items": {
      "12": {"factors": [2,2,3], "is_prime": false, "verified": true},
      "13": {"factors": [13], "is_prime": true, "verified": true},
      ...
    }
  }

ایندکس:
  {
    "version": "1.0",
    "updated": "2026-10-26",
    "ranges": [
      {"start": 0, "end": 999, "file": "range_0000_0999.json", "items": 999, "size_bytes": 28000},
      {"start": 1000, "end": 1999, "file": "range_1000_1999.json", "items": 1000, "size_bytes": 28500},
      ...
    ],
    "total_items": 10000,
    "total_size": "1.2 MB"
  }
"""
import os, json, math, time
from pathlib import Path

OUTPUT_BASE = "/home/z/my-project/download/distributed_factors"
RANGE_SIZE = 1000  # هر فایل 1000 عدد


def sieve_of_eratosthenes(limit):
    """غربال اراتوستن — همه‌ی پرایم‌ها تا limit"""
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(math.isqrt(limit)) + 1):
        if sieve[i]:
            sieve[i*i::i] = bytes(len(sieve[i*i::i]))
    return [i for i in range(limit + 1) if sieve[i]]


def factorize_small(n, primes_list):
    """فاکتوربندی با trial division با پرایم‌های از پیش محاسبه‌شده"""
    if n <= 1:
        return {"factors": [], "is_prime": n >= 2, "verified": True}
    
    factors = []
    remaining = n
    for p in primes_list:
        if p * p > remaining:
            break
        while remaining % p == 0:
            factors.append(p)
            remaining //= p
    if remaining > 1:
        factors.append(remaining)
    
    is_prime = len(factors) == 1 and factors[0] == n
    return {
        "factors": factors,
        "is_prime": is_prime,
        "verified": True,
        "n_factors": len(factors),
    }


def build_distributed_factors(max_n, range_size=RANGE_SIZE):
    """
    ساخت فایل‌های توزیع‌شده‌ی فاکتورها تا max_n
    """
    print(f"⚙️  ساخت فایل‌های توزیع‌شده تا {max_n:,}")
    print(f"   اندازه‌ی هر range: {range_size}")
    
    # ۱) غربال پرایم تا sqrt(max_n)
    sqrt_n = int(math.isqrt(max_n)) + 1
    print(f"   غربال پرایم تا {sqrt_n:,} ...")
    primes = sieve_of_eratosthenes(sqrt_n)
    print(f"   تعداد پرایم: {len(primes):,}")
    
    # ۲) ساخت پوشه
    os.makedirs(OUTPUT_BASE, exist_ok=True)
    
    # ۳) ساخت فایل‌های range
    ranges_info = []
    total_items = 0
    start_time = time.time()
    
    for range_start in range(0, max_n + 1, range_size):
        range_end = min(range_start + range_size - 1, max_n)
        file_name = f"range_{range_start:07d}_{range_end:07d}.json"
        file_path = os.path.join(OUTPUT_BASE, file_name)
        
        items = {}
        for n in range(range_start, range_end + 1):
            result = factorize_small(n, primes)
            items[str(n)] = result
            total_items += 1
        
        # حجم فایل
        content = {
            "range_start": range_start,
            "range_end": range_end,
            "count": len(items),
            "items": items,
        }
        with open(file_path, 'w') as f:
            json.dump(content, f, separators=(',', ':'))
        
        size_bytes = os.path.getsize(file_path)
        ranges_info.append({
            "start": range_start,
            "end": range_end,
            "file": file_name,
            "items": len(items),
            "size_bytes": size_bytes,
        })
        
        if (range_start // range_size) % 10 == 0:
            elapsed = time.time() - start_time
            print(f"   range {range_start}-{range_end}: {len(items)} items, {size_bytes} bytes ({elapsed:.1f}s)")
    
    # ۴) ساخت ایندکس مرکزی
    total_size = sum(r["size_bytes"] for r in ranges_info)
    index = {
        "version": "1.0",
        "updated": time.strftime("%Y-%m-%d"),
        "range_size": range_size,
        "max_n": max_n,
        "ranges": ranges_info,
        "total_items": total_items,
        "total_ranges": len(ranges_info),
        "total_size_bytes": total_size,
        "total_size_human": f"{total_size / 1024 / 1024:.2f} MB" if total_size > 1024*1024 else f"{total_size / 1024:.2f} KB",
        "format": "JSON",
        "compression": "none",
        "description": "فاکتورهای اعداد ۰ تا max_n، توزیع‌شده در فایل‌های range_size تایی",
    }
    
    index_path = os.path.join(OUTPUT_BASE, "index.json")
    with open(index_path, 'w') as f:
        json.dump(index, f, indent=2, ensure_ascii=False)
    
    elapsed = time.time() - start_time
    print(f"\n✅ تکمیل شد در {elapsed:.1f} ثانیه")
    print(f"   کل فایل‌ها: {len(ranges_info)}")
    print(f"   کل items: {total_items:,}")
    print(f"   حجم کل: {index['total_size_human']}")
    print(f"   ایندکس: {index_path}")
    return index


def query_distributed_factors(n):
    """
    جست‌وجوی فاکتورها در فایل‌های توزیع‌شده
    """
    index_path = os.path.join(OUTPUT_BASE, "index.json")
    if not os.path.exists(index_path):
        return None, "ایندکس پیدا نشد"
    
    with open(index_path, 'r') as f:
        index = json.load(f)
    
    range_size = index["range_size"]
    range_idx = n // range_size
    
    if range_idx >= len(index["ranges"]):
        return None, f"عدد {n} خارج از بازه‌ی پوشش‌شده"
    
    range_info = index["ranges"][range_idx]
    file_path = os.path.join(OUTPUT_BASE, range_info["file"])
    
    if not os.path.exists(file_path):
        return None, f"فایل {range_info['file']} پیدا نشد"
    
    with open(file_path, 'r') as f:
        data = json.load(f)
    
    if str(n) in data["items"]:
        return data["items"][str(n)], None
    return None, f"عدد {n} در فایل نیست"


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--max', type=int, default=10000, help='حداکثر عدد')
    parser.add_argument('--range', type=int, default=1000, help='اندازه‌ی هر فایل range')
    parser.add_argument('--query', type=int, help='جست‌وجوی یک عدد')
    args = parser.parse_args()
    
    if args.query is not None:
        result, err = query_distributed_factors(args.query)
        if err:
            print(f"❌ {err}")
        else:
            print(f"✅ فاکتور {args.query}:")
            print(f"   عوامل: {result['factors']}")
            print(f"   اول؟ {result['is_prime']}")
            print(f"   تعداد عوامل: {result['n_factors']}")
    else:
        build_distributed_factors(args.max, args.range)


if __name__ == '__main__':
    main()
