class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        stack = []
        for val in operations:
            if '+' == val:
                sum_score = stack[-1] + stack[-2]
                stack.append(sum_score)
            elif 'D' == val:
                dup_score = 2 * stack[-1]
                stack.append(dup_score)
            elif 'C' == val:
                stack.pop()
            else:
                stack.append(int(val))
        return sum(stack)
            
