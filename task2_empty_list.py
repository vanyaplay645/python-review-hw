def get_max(nums):
    '''Получить максимальное значение из списка'''
    if not nums: return None
    maximum = nums[0]
    for n in nums:
        if n > maximum:
            maximum = n
    return maximum