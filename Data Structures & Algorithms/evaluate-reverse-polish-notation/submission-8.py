class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "-", "*", "/"]
        stack = [] #9, 4
        res = 0 #9
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else: #está en operators
                b, a = stack.pop(), stack.pop()
                if token == "+":
                    res = a + b
                elif token == "-":
                    res = a - b
                elif token == "*":
                    res = a * b
                else:
                    res = int(a / b)
                stack.append(res)
        return stack[-1]
        """ tokens=["1","2","+","3","*","4","-"] """
        