def sum_positive(numbers):
    '''Положительное значение'''
    total = 0
    for n in numbers:
        if n > 0:
            total = total + n
    return total