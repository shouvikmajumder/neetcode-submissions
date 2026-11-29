class Solution:
    def isValid(self, s: str) -> bool:

        parent_dict = {"}":"{",")":"(","]":"["}

        stack = []

        for right in range(len(s)):
            current_char = s[right]
            if current_char in parent_dict:
                if stack and stack[-1] == parent_dict[current_char]:
                    stack.pop()
                    continue 
            stack.append(current_char)



        return stack == []


