def sum_positive(numbers):
    """Сумма строго положительных чисел (ноль не входит)."""
    total = 0
    for n in numbers:
        if n > 0:
            total = total + n
    return total