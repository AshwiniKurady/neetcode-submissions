class Solution:
    def isValid(self, s: str) -> bool:
        paranthesis_stack = deque()
        paranthesis_dict = {"(":")","{":"}","[":"]"}
        for char in s:
            if char in paranthesis_dict:
                paranthesis_stack.append(char)   

            else:
                if not paranthesis_stack:  # stack empty
                    return False
                top =  paranthesis_stack.pop()
                if paranthesis_dict[top] != char:
                    return False
        return not paranthesis_stack