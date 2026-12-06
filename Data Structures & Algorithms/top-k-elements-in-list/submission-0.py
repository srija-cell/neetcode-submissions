class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        for num in nums:
            if num in map:
                map[num] += 1
            else:
                map[num] = 1
        sorted_values = sorted(map, key=map.get, reverse=True)
        return sorted_values[:k]
            