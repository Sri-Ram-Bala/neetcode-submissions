class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            s = sorted(s)
            t = sorted(t)
            j = 0
            for i in range (len(s)):
                if s[i] == t[j]:
                    j += 1
                else:
                    return False
            return True
        else:
            return False