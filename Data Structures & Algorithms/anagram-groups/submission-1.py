from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq_map = defaultdict(list)

        for word in strs:
            alpha_count = [0] * 26
            for char in word:
                alpha_count[ord(char) - ord('a')] += 1
            
            key = tuple(alpha_count)
            freq_map[key].append(word)
        return list(freq_map.values())
