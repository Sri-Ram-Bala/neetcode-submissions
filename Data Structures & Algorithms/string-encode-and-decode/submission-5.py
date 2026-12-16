class Solution:
    SHIFT = -8
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return '***'
        encoded_text = ""
        string = "<?>".join(strs)
        for char in string:
            encoded_text += chr(ord(char) + self.SHIFT)
        return encoded_text

    def decode(self, s: str) -> List[str]:
        if s == '***':
            return []
        decoded_text = ""
        for char in s:
            decoded_text += chr(ord(char) - self.SHIFT)
            
        decoded_string = decoded_text.split("<?>")
        return decoded_string