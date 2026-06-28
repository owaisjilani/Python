li =[1,5,6,8]
#li=li.__add__([2,3])
li.insert(1, 4)

#li.extend([7,9])
print(li)
def reverse_number(x):
    sign = -1 if x < 0 else 1
    x *= sign
    reversed_x = int(str(x)[::-1])
    return sign * reversed_x

# Example usage:
print(reverse_number(123))   # Output: 321
print(reverse_number(-456))  # Output: -654

def reversenumber(num):
    sign = -1 if num < 0 else 1
    rev=0
    while num>0:
        last_digit= num % 10
        rev= rev * 10 + last_digit
        num= num // 10
    return sign * rev


print(reversenumber(67876))   # Output: 67876