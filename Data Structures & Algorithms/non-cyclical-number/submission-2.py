class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        def helper(n):
            if n==1: return True
            if n in seen: return False
            seen.add(n)
            digits=[]
            while n != 0:
                digits.append(n%10)
                n=n//10
            squares = [x**2 for x in digits]
            squaresum = sum(squares)
            return helper(squaresum)
        return helper(n)
