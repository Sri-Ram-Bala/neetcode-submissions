class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        cleanStr = re.sub(r'[^a-zA-Z0-9]', '', s)

        
        if cleanStr == cleanStr[::-1]:  #reverse the string cleanStr
            return True
        else:
            return False