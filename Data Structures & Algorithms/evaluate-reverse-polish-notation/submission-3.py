class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                stack.append(token)
                continue
            
            if token == "+":
                val1, val2 = int(stack.pop()), int(stack.pop())
                stack.append(str(val1 + val2))
            elif token == "*":
                val1, val2 = int(stack.pop()), int(stack.pop())
                stack.append(str(val1 * val2))
            elif token == "-":
                val1, val2 = int(stack.pop()), int(stack.pop())
                stack.append(str(val2 - val1))
            elif token == "/":
                val1, val2 = int(stack.pop()), int(stack.pop())
                stack.append(str(int(val2 / val1)))
        
        return int(stack[0])