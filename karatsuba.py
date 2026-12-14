def karatsuba(x, y):
    # BASE CASE: both numbers have 1 digit
    if x < 10 and y < 10:
        return x * y

    # n = number of digits (we take the larger of the two)
    n = max(len(str(x)), len(str(y)))
    half = n // 2

    # Split into halves: x = a·10^half + b,  y = c·10^half + d
    a, b = divmod(x, 10**half)
    c, d = divmod(y, 10**half)

    # ONLY 3 RECURSIVE CALLS
    ac = karatsuba(a, c)                  # step 1
    bd = karatsuba(b, d)                  # step 2
    sum_product = karatsuba(a + b, c + d) # step 3: (a+b)(c+d)

    # GAUSS' TRICK: (a+b)(c+d) - ac - bd = ad + bc
    ad_plus_bc = sum_product - ac - bd    # step 4

    # Combine: 10^(2·half)·ac + 10^half·(ad + bc) + bd
    return 10**(2 * half) * ac + 10**half * ad_plus_bc + bd


print(karatsuba(5678, 1234))  # 7006652
print(karatsuba(12, 34))      # 408
