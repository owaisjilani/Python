def group_anagram(words):
    res={}
    for wd in words:
        w="".join(sorted(wd))
        res.setdefault(w,[]).append(wd)
    return res

words=["eat","tea","nat","ate","tan","bat"]
res= group_anagram(words)
print(list(res.values()))
