class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hash_map = {")": "(", "}" : "{", "]": "["}
        for c in s:
            if c in hash_map:
                if not stack:
                    return False
                if stack[-1] != hash_map[c]:
                    return False
                stack.pop()
            else:
                stack.append(c)
        if stack:
            return False 
        else:
            return True
