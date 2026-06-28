class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        char = {}
        for c in s:
            char[c] = char.get(c, 0) + 1

        for i, ch in enumerate(s):
            if char[ch] == 1:
                return i
        return -1    