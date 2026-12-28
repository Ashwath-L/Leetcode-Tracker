# Last updated: 12/28/2026, 3:10:05 PM
1class Solution(object):
2    def rotate(self, nums, k):
3        n = len(nums)
4        k = k % n
5
6        nums.reverse()
7        nums[:k] = reversed(nums[:k])
8        nums[k:] = reversed(nums[k:])