class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lc = set(nums)
        longest = 0
        for num in lc:
            length = 1
            if num-1 not in lc: #telling where to start from
                while num+1 in lc:
                    num+=1
                    length+=1
                longest = max(longest, length)
        return longest