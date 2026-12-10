# 300. Longest Increasing Subsequence / 最长递增子序列
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/longest-increasing-subsequence/
# 思路：动态规划。dp[i] 表示「以 nums[i] 结尾的最长严格递增子序列长度」，每个位置至少是 1。
#       对每个 i 回看所有 j < i，若 nums[i] > nums[j]，就可以接在 j 后面，取 dp[j] + 1 的最大值。
#       答案是所有 dp[i] 里的最大值（不一定是最后一项）。
# 复杂度：时间 O(n²)，空间 O(n)
# 坑：条件是严格大于 nums[j]；最后要 max(dp) 而不是 dp[-1]，最长的那条不一定以最后一个数结尾。
#     另外 n ≥ 1（题目保证），否则 max(dp) 会报空序列。

from typing import List


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        size = len(nums)
        dp = [1 for _ in range(size)]

        for i in range(size):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)