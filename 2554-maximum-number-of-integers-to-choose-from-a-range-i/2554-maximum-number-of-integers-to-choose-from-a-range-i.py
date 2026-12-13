class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        max_int,s = 0,0
        nvs = set(banned)
        l = [x for x in range(1,n+1) if x not in nvs]
        l.sort()
        lp=0
        rp=len(l)-1
        m=(lp+rp)//2
        while lp<=rp:
            m=(lp+rp)//2
            if sum(l[0:m+1]) <maxSum:
                lp=m+1
            elif sum(l[0:m+1])> maxSum:
                rp=m-1
            else:
                return m+1
        return rp+1