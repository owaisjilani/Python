def move_zeroes(nums):
    """
    :type nums: List[int]
    :rtype: None Do not return anything, modify nums in-place instead.
    """
    ind = 0
    for num in nums:
        if num != 0:
            nums[ind] = num
            ind += 1

    for i in range(ind, len(nums)):
        nums[i] = 0

#Another simple solution
def move_zero(nums):
    for num in nums:
        if num == 0:
            nums.remove(num)
            nums.append(num)
    return nums

inp = [0, 0, 0, 3, 12,4]
move_zero(inp)
print(f"Solution : {inp}")
