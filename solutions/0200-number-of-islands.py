# 200. Number of Islands / 岛屿数量
# 难度：中等    语言：Python3    日期：2026-11-27
# 链接：https://leetcode.cn/problems/number-of-islands/
# 思路：DFS 遍历 + 原地标记。逐格扫描网格，每遇到一个还没访问过的 '1'，说明发现了
#       一座新岛，答案 +1；然后用 DFS 把与它四方向连通的所有 '1' 全部改成 '0'
#       （相当于打上"已访问"标记），这样同一座岛不会被重复统计。
#       DFS 的四个方向都要递归；越界、或者当前格不是 '1'（是水或已访问）就直接返回。
#       岛屿只按水平/垂直方向相连，斜对角不相连，所以递归只看上下左右。
# 复杂度：时间 O(m*n)（每个格子最多被访问常数次），空间 O(m*n)（递归栈最坏情况）


from typing import List


class Solution:
    def dfs(self, grid: List[List[str]], i: int, j: int) -> None:
        m, n = len(grid), len(grid[0])
        if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] == '0':
            return
        grid[i][j] = '0'          # 标记为已访问，防止同一座岛被重复统计
        self.dfs(grid, i - 1, j)
        self.dfs(grid, i, j - 1)
        self.dfs(grid, i + 1, j)
        self.dfs(grid, i, j + 1)

    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    self.dfs(grid, i, j)
                    count += 1
        return count
