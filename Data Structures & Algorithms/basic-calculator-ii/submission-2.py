class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        op = '+'
        num = 0
        s = s.replace(' ', '')
        size = len(s)
        i = 0
        while i < size:
            ch = s[i]
            if ch.isdigit():
                num = num * 10 + int(ch)
            if (not ch.isdigit()) or i == size - 1:
                if op == '+':
                    stack.append(num)
                elif op == '-':
                    stack.append(-num)
                elif op == '*':
                    stack.append(stack.pop() * num)
                elif op == '/':
                    stack.append(int(stack.pop() / num))
                op = ch
                num = 0
            i += 1
        return sum(stack)
                    