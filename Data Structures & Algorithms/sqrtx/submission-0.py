class Solution:
    def mySqrt(self, x: int) -> int:
        l,r = 1, x//2
        while(l<r):
            m = l + (r-l)//2
            power=m*m
            if power == x:
                return m
            elif power > x:
                r = m - 1
            elif power < x:
                l = m + 1

        return l-1 if l*l > x else l