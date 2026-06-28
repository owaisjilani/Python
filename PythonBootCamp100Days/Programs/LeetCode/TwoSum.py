def twoSum(nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []


def twoSumMap(nums, target):
    map = {}
    for i in range(len(nums)):
        secondElement = target - nums[i]
        #if (map.get(secondElement)):
        if (secondElement in map):
            return [map[secondElement], i]
        map[nums[i]] = i
    return []

#print(twoSum([1, 7, 2, 11, 15], 9))
print(twoSumMap([7, 1, 2, 11, 15], 9))
