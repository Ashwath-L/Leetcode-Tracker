# Last updated: 12/28/2026, 2:35:00 PM
1class Solution(object):
2    def checkEqualPartitions(self, nums, target):
3        n = len(nums)
4        for i in range(1 << n):
5            a = 1
6            b = 1
7
8            for j in range(n):
9                if i & (1 << j):
10                    a *= nums[j]
11                else:
12                    b *= nums[j]
13
14            if a == target and b == target:
15                return True
16
17        return False
18        