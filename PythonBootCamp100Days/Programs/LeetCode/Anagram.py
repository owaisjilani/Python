from collections import Counter
def isAnagram(s, t):
  if Counter(s)==Counter(t):
      print(f"This is Anagram {s}")
  else:
      print(f"Not an Anagram {t}")

#isAnagram("owais","owias")

def isAnagramWord(s,t):
    word1={}
    word2={}
    for ch in s:
        word1[ch]=word1.get(ch,0) +1
    for chi in t:
        word2[chi]=word2.get(chi,0) +1
    return word1==word2


print(isAnagramWord("owais","siaow"))

