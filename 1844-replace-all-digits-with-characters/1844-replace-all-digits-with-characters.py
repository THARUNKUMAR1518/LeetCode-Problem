class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []
        for i in range(len(s)):
            if i % 2 == 1:
                res.append(self.shift(s[i - 1], int(s[i])))
            else:
                res.append(s[i])
        return "".join(res)

    def shift(self, c: str, x: int) -> str:
        return chr(ord(c) + x)