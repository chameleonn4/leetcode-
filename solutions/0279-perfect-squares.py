# 279. Perfect Squares / 完全平方数
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/perfect-squares/
# 思路：完全背包。把 1²、2²、3²… 当成「物品」，每个物品可以重复使用，
#       容量是 n，问凑满容量最少用几件物品。
#       dp[w] 表示凑出 w 最少需要几个完全平方数，初始给一个不可能的大值 n + 1，
#       dp[0] = 0；外层枚举平方数 square、内层从小到大枚举容量 w（从小到大是为了让同一件
#       物品可以被重复选），转移 dp[w] = min(dp[w], dp[w - square] + 1)。
# 复杂度：时间 O(n√n)（物品数 √n × 容量 n），空间 O(n)
# 坑：内层容量必须从小到大遍历（完全背包）；如果从大到小遍历就变成 0-1 背包，
#     每个平方数只能用一次，答案会偏大。
# 坑：dp 初值不能写 inf 以外的 int 大值再参与 min 运算而溢出——这里用 n + 1 就够大，
#     因为最坏情况全是 1（用 n 个 1）。


import math


class Solution:
    def numSquares(self, n: int) -> int:
        # dp[x] 的含义：凑出数字 x，最少需要几个完全平方数
        # 初始填很大的值 n+1，代表暂时没有找到方案
        dp = [n + 1 for _ in range(n + 1)]
        dp[0] = 0   # 凑数字 0，不需要任何平方数，数量为 0

        # i 用来生成平方数：1²、2²、3²…，不超过 n
        max_i = int(math.sqrt(n))
        for i in range(1, max_i + 1):
            square = i * i      # 当前平方数，相当于「物品」

            # 完全背包：从小到大遍历容量，可以重复选同一个平方数
            for w in range(square, n + 1):
                # 两种选择取更小值：
                # 1. 不使用这个平方数：保留原来 dp[w]
                # 2. 使用这个平方数：先凑 w - square，再加这 1 个
                dp[w] = min(dp[w], dp[w - square] + 1)

        # 题目一定有解（至少可以全部用 1），直接返回
        return dp[n]