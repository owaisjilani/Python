def length_of_longest_substring(s):
    left =0
    max_l=0
    sub =set()

    for i in range(len(s)):
        while s[i] in sub:
            sub.remove(s[left])
            left+=1
        sub.add(s[i])
        max_l= max(max_l, i-left+1)
    return max_l



def length_of_longest_subs(s):
    last_seen = {}
    lt = 0
    max_len = 0

    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= lt:
            lt = last_seen[ch] + 1

        last_seen[ch] = right
        max_len = max(max_len, right - lt + 1)

    return max_len


print(length_of_longest_subs("abbc"))