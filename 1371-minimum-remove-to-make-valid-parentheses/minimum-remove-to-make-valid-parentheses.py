class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        stack = []
        to_remove = set()

        for i, ch in enumerate(s):
            if ch == '(':
                stack.append(i)
            elif ch == ')':
                if stack:
                    stack.pop()
                else:
                    # Unmatched closing parenthesis
                    to_remove.add(i)

        # Any remaining indices in stack are unmatched opening parentheses
        to_remove.update(stack)

        return "".join(ch for i, ch in enumerate(s) if i not in to_remove)