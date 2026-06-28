from collections import Counter
import heapq

def top_k_frequent(nums, k):
    frequency = {}
    # Count frequency
    for num in nums:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1
    # Convert dictionary into list of (key, value) pairs
    items = list(frequency.items())
    # Sort by frequency in descending order
    items.sort(key=lambda x: x[1], reverse=True)
    result = []
    # Take first k elements
    for i in range(k):
        result.append(items[i][0])
    return result

#**************************   Other Solution Similar without Lambda  **************************

def top_k_frequent_v1(nums, k):
    frequency = {}
    for num in nums:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    sorted_items = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    print (f"Sorted Items {sorted_items}")
    result = []
    for i in range(k):
        result.append(sorted_items[i][0])
    return result

#Option 2
def top_k_frequent_v2(nums, k):
    # 1. Create a frequency map (Hash Map)
    # {1: 3, 2: 2, 3: 1}
    count = Counter(nums)

    # 2. Use heapq to find the k largest based on the count
    # This approach is O(N log K)
    return heapq.nlargest(k, count.keys(), key=count.get)

# Test the function
nums = [9,9,5,5,5,5,5,1, 1, 1, 2, 2, 3]
k = 2
print(top_k_frequent_v1(nums, k))  # Output: [5, 1, 9]
