class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = {}
        for word in strs:
            sort_strs = ''.join(sorted(word)) 
            if sort_strs not in output:
                output[sort_strs] = []
            output[sort_strs].append(word)
        return list(output.values())