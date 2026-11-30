# Last updated: 11/30/2026, 9:54:02 AM
1
2class Solution(object):
3    def exist(self, board, word):
4        m = len(board)
5        n = len(board[0])
6
7        def dfs(i, j, b):
8            if b == len(word):
9                return True
10
11            if i < 0 or j < 0 or i >= m or j >= n:
12                return False
13
14            if board[i][j] != word[b]:
15                return False
16
17            temp = board[i][j]
18            board[i][j] = "#"
19
20            found = (dfs(i+1, j, b+1) or
21                     dfs(i-1, j, b+1) or
22                     dfs(i, j+1, b+1) or
23                     dfs(i, j-1, b+1))
24
25            board[i][j] = temp
26
27            return found
28
29        for i in range(m):
30            for j in range(n):
31                if dfs(i, j, 0):
32                    return True
33
34        return False
35