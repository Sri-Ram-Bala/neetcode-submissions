class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        maps = {}
        for num in nums:
            if maps.get(num):
                maps[num] += 1
            else:
                maps[num] = 1

        sort_maps = dict(sorted(maps.items(), key=lambda x: x[1], reverse=True))
        top = list(sort_maps.keys()) 
        return top[:k]