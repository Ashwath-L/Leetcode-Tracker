# Last updated: 12/28/2026, 2:17:50 PM
1class Solution(object):
2    def arraySign(self, nums):
3        a=1
4        for i in nums:
5            a*=i
6        if(a>0):
7            return 1
8        elif(a==0):
9            return 0
10        else:
11            return -1