class Solution:
    def calculate(self, s: str) -> int:
        op = '+'
        num = 0
        stack = []
        i = 0
        s = s.replace(' ', '')
        while i < len(s):
            ch = s[i]
            if ch.isdigit():
                num = int(ch) + num * 10
            if (not ch.isdigit()) or i == len(s) -1:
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
