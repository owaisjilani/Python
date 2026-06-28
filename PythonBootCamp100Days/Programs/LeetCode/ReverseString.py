def reverselist(s):
    """
    Do not return anything, modify s in-place instead.
    """
    #for s in range(len(s)):
    s.reverse()
my_list = ["Owais","is","a","good","boy"]
reverselist(my_list)
print(my_list) #O/p ['boy', 'good', 'a', 'is', 'Owais']

def reverse_string(s):
    """
    Do not return anything, modify s in-place instead.
    """
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
word = "This is my String"
reverse_string( list(word))
print(word)   #O/p "This is my String " because list(word) creates a brand-new,
# temporary copy of your string as a list. Your function successfully reverses that temporary copy in-place,
# but then Python immediately deletes it from memory because it wasn't saved to a variable.

word= list(word)
reverse_string(word)
print(word)  #O/p ['g', 'n', 'i', 'r', 't', 'S', ' ', 'y', 'm', ' ', 's', 'i', ' ', 's', 'i', 'h', 'T']

oneString= "".join(word)
print(oneString)  #O/p "gnirtS ym si sihT"

def reverse(s):
    for i in range(len(s) // 2):
        s[i], s[len(s)-1 - i] = s[len(s)-1 - i], s[i]

word = "malayalam is a palindrome"
wd = list(word)
reverse(wd)
print("".join(wd))  #O/p "emordnilap a si malayalam"

singleword = "Reverse this string"
print(singleword[::-1])  #O/p "gnirts siht esreveR"

listOfWords = ["10", "20", "30", "40", "50"]
reversedList = listOfWords[1:4]
print(reversedList)  #O/p ['20', '30', '40']
sliceword = "Python"
sliceword[-3:] #O/p hon
sliceword = sliceword[1:1000] #No error because slicing is forgiving, it will just return up to the end of the string if the end index is out of range.
sliceword[:] #O/p "Python"
print(sliceword)
arr = [0, 1, 2, 3, 4, 5]
arr = arr[1:5:2] #O/p [1, 3] because it starts at index 1, goes up to but not including index 5, and takes every 2nd element.
print(arr)
L = [1, 2, 3, 4, 5]
L[1:3] = [0] #O/p   [1,0,4,5] because it replaces the elements at index 1 and 2 (which are 2 and 3) with the single element 0.
print(L)


rotateList = [1, 2, 3, 4, 5]
k = 2
k = k % len(rotateList)  # Handle cases where k is greater than the length of the list
rotateList = rotateList[-k:]+rotateList[:-k] # [ 4, 5, 1, 2, 3]
rotateList = rotateList[k:]+rotateList[:k] # [3, 4, 5, 1, 2]
print(rotateList)  #






