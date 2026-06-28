def removeDuplicates(nums):
    temp = 0
    for i in range(1, len(nums)):
        if nums[temp] != nums[i]:
            temp += 1
            nums[temp]=nums[i]
    print(nums)
    return temp+1

result= removeDuplicates([0,0,1,1,1,2,2,3,3,4]) #O/p [1, 2]
print(result)
res = removeDuplicates([1,1,2]) #O/p [1, 2]
print(res)