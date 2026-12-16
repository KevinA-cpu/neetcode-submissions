class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for ops in operations:
            print(stack, ops)
            try:
                answer = int(ops)
                stack.append(answer)
            except ValueError:
                pass
            if ops == "+":
                first = stack[-1]
                second = stack[-2]
                stack.append(first+second)
            elif ops == "D":
                stack.append(stack[-1]*2)
            elif ops == "C":
                stack.pop()
        return sum(stack)
