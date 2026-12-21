class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        bops = set(["+", "-", "*", "/"])
        for token in tokens:
            if token in bops:
                val2 = stack.pop()
                val1 = stack.pop()
                if token == "+":
                    stack.append(val1 + val2)
                elif token == "-":
                    stack.append(val1 - val2)
                elif token == "*":
                    stack.append(val1 * val2)
                elif token == "/":
                    stack.append(int(val1 / val2))
                else:
                    print("binary op not handled")
            else:
                stack.append(int(token))

        return stack.pop()