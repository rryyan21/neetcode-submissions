class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operations = ["+", "-", "*", "/"]
        for c in tokens:
            if c not in operations:
                stack.append(int(c))
            
            if c == "+":
                num2, num1 = stack.pop(), stack.pop()
                stack.append(num1+num2)
            elif c == "-":
                num2, num1 = stack.pop(), stack.pop()
                stack.append(num1-num2)
            elif c == "*":
                num2, num1 = stack.pop(), stack.pop()
                stack.append(num1*num2)
            elif c == "/":
                num2, num1 = stack.pop(), stack.pop()
                stack.append(int(num1/num2))
        
        return stack[-1]