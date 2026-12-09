# 198. House Robber / 打家劫舍
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/house-robber/
# 思路：一维动态规划。dp[i] 表示「前 i 间房最多能偷多少钱」（i 从 0 开始算前缀长度），
#       对第 i 间房（值 nums[i-1]）只有两种选择：
#         偷：dp[i - 2] + nums[i - 1]（隔一间，才能不触发报警）；
#         不偷：dp[i - 1]（沿用前面的最好结果）。
#       取两者较大值。边界 dp[0] = 0（没房子）、dp[1] = nums[0]（只有一间，必偷）。
#       因为只依赖前两项，可以直接返回 dp[size]。
# 复杂度：时间 O(n)，空间 O(n)（还可以用两个变量滚动优化成 O(1)）
# 坑：dp 的长度是 size + 1，dp[i] 对应的是「前 i 间」，取值时要用 nums[i - 1]，
#     写成 nums[i] 会整体错位，最后一间跑到数组外面去。


from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        size = len(nums)
        if size == 0:
            return 0

        dp = [0 for _ in range(size + 1)]
        dp[0] = 0
        dp[1] = nums[0]

        for i in range(2, size + 1):
            dp[i] = max(dp[i - 2] + nums[i - 1], dp[i - 1])

        return dp[size]