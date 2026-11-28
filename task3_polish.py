def filter_even(nums):
    '''фильтр чисел'''
    res = []
    for n in nums:
        if nums[n] % 2 == 0:
            res.append(nums[n])
    return res