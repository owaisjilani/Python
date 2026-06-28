def product_of_array(nums):
    res=1
    for i in nums:
        res*=i
    for i in range(len(nums)):
        if nums[i]==0:
            nums[i]=0
        nums[i]=int(res/nums[i])
    return nums


# a=product_of_array([1,2,3,4])
# print(a)


def product_except_self(nums):
    zero_count = 0
    product = 1
    # Count zeros and multiply non-zero numbers
    for num in nums:
        if num == 0:
            zero_count += 1
        else:
            product *= num
    result = []
    for num in nums:
        if zero_count > 1:
            result.append(0)
        elif zero_count == 1:
            if num == 0:
                result.append(product)
            else:
                result.append(0)
        else:
            result.append(product // num)
    return result

a=product_except_self([1,2,3,4])
print(a)


def product_except_self(nums):

    result = [1] * len(nums)

    # Left products
    left = 1
    for i in range(len(nums)):
        result[i] = left
        left = left * nums[i]

    # Right products
    right = 1
    for i in range(len(nums)-1, -1, -1):
        result[i] = result[i] * right
        right = right * nums[i]

    return result