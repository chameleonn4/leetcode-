# 152. Maximum Product Subarray / 乘积最大子数组
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/maximum-product-subarray/
# 思路：动态规划，同时维护「以 i 结尾的最大乘积」和「以 i 结尾的最小乘积」。
#       之所以要记最小值，是因为负数乘负数会翻盘：前一个最小（最负）的值乘以当前负数，
#       反而可能变成最大。转移时三个候选比大小：最大×当前、最小×当前、当前数自己（重新开一段）。
#       答案是所有 dp_max 里的最大值。
# 复杂度：时间 O(n)，空间 O(n)（dp_max / dp_min 可以滚成一对变量，空间降到 O(1)）
# 坑：只记最大值会错在 [-2, 3, -4] 这种「负负得正」上；另外当前数是 0 时三个候选里
#     会自然选 0，等于把子数组在 0 处断开，不用额外处理。

from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        # dp_max[i]: 以 nums[i] 结尾的子数组最大乘积
        dp_max = [0] * n
        # dp_min[i]: 以 nums[i] 结尾的子数组最小乘积
        dp_min = [0] * n

        # 第一个元素，只能是自己
        dp_max[0] = nums[0]
        dp_min[0] = nums[0]

        # 从第二个数开始遍历
        for i in range(1, n):
            # 三个选择：
            # 1. 前面的最大值 × 当前数
            # 2. 前面的最小值 × 当前数（负数翻盘）
            # 3. 直接从当前数重新开始子数组
            option1 = dp_max[i - 1] * nums[i]
            option2 = dp_min[i - 1] * nums[i]
            option3 = nums[i]

            dp_max[i] = max(option1, option2, option3)
            dp_min[i] = min(option1, option2, option3)

        # 所有以各个位置结尾的最大乘积里挑最大的
        return max(dp_max)