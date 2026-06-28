def count_substring_overlapping(string, sub):
    count = 0
    sub_len = len(sub)
    # Loop through the string, stopping where the substring can no longer fit
    for i in range(len(string) - sub_len + 1):
        # Check if the slice matches the substring
        if string[i:i + sub_len] == sub:
            count += 1
    return count

# Example:
print(count_substring_overlapping("banana", "ana"))  # Output: 2