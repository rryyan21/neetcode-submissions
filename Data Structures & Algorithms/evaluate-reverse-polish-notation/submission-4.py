class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for c in tokens:
            if c not in {"+", "-", "*", "/"}:
                stack.append(int(c))
                continue

            right = stack.pop()
            left = stack.pop()

            if c == "+":
                stack.append(left+right)
            elif c == "-":
                stack.append(left-right)
            elif c == "*":
                stack.append(left*right)
            elif c == "/":
                stack.append(int(left/right))
        
        return stack[-1]