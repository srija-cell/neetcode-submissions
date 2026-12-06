class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s))+ "#" + s 
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            hash_index = i

            while s[hash_index] != "#":
                hash_index += 1

            length_word = int(s[i:hash_index])

            start_word = hash_index + 1

            end_word = start_word + length_word 

            res.append(s[start_word:end_word])

            i = end_word
            
        return res
