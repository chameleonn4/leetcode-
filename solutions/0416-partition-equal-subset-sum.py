# 416. Partition Equal Subset Sum / 分割等和子集
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/partition-equal-subset-sum/
# 思路：0/1 背包。总和 total 是奇数直接不可能平分；否则问题等价于「能否从 nums 里挑一些数，
#       凑出 total // 2」。dp[s] 表示能否凑出和为 s，dp[0] = True（什么都不选）。
#       逐个数字做 0/1 背包，内层金额必须从大到小遍历。
# 复杂度：时间 O(n × target)，空间 O(target)，target = total / 2
# 坑：内层一定要倒序 —— 正序就变成完全背包，同一个数字会被反复选，[1] 这类用例会误判成 True；
#     另外 range 的下界是 num - 1，写成 num 会漏掉「只选这个数」的情况。

from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = 0
        for num in nums:
            total += num

        # 和是奇数，不可能平分
        if total % 2 == 1:
            return False

        target = total // 2

        # dp[s] 代表：能不能凑出和为 s
        dp = [False] * (target + 1)
        dp[0] = True  # 和为 0，什么都不选就可以

        for num in nums:
            # 0/1 背包：从后往前遍历，防止同一个数字反复选
            for s in range(target, num - 1, -1):
                # 要么之前已经凑出 s；要么凑出 s-num，再加上当前 num
                dp[s] = dp[s] or dp[s - num]

        return dp[target]