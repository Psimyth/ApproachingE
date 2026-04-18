from decimal import Decimal, getcontext

def calculate_e_from_optimization(target_digits):
    """
    Calculates e by finding the maximum of n^(1/n^2).
    The maximum occurs exactly at n = sqrt(e).
    """
    # Use internal padding to prevent rounding errors during the search
    internal_padding = 25
    getcontext().prec = target_digits + internal_padding
    
    def high_prec_ln(x, iters):
        """High-precision natural log to fuel our search."""
        num = (x - 1) / (x + 1)
        num_sq = num * num
        result = Decimal(0)
        term = num
        for k in range(1, iters):
            prev_result = result
            result += term / (2 * k - 1)
            term *= num_sq
            if result == prev_result:
                break
        return 2 * result

    # Initial guess for sqrt(e)
    n = Decimal('1.6487') 
    ln_iters = int((target_digits + internal_padding) * 1.5)
    
    # Newton's Method: Finding the peak where 1 - 2*ln(n) = 0
    for i in range(15):
        prev_n = n
        n = n + (n / 2) * (1 - 2 * high_prec_ln(n, ln_iters))
        if abs(n - prev_n) < Decimal(10)**-(target_digits + 5):
            break

    # Since peak n = sqrt(e), then e = n^2
    raw_e = n**2
    
    # Format and round to the exact requested precision
    getcontext().prec = target_digits
    return +raw_e

# Output the first 100 digits of e
N = 100
result = calculate_e_from_optimization(N)
print(f"e to {N} digits:\n{result}")
