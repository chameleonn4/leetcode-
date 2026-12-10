# 322. Coin Change / 零钱兑换
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/coin-change/
# 思路：完全背包。dp[c] 表示「凑出金额 c 最少要几枚硬币」，dp[0] = 0，其余先置成无穷大。
#       外层枚举硬币、内层正序遍历金额（金额从小到大），这样同一枚硬币可以被重复使用，
#       每枚硬币用之前先比较 dp[c] 和 dp[c - coin] + 1。最后 dp[amount] 仍是无穷大说明凑不出，返回 -1。
# 复杂度：时间 O(amount × len(coins))，空间 O(amount)
# 坑：内层必须正序 —— 倒序就变成 0/1 背包，每种硬币只能用一次，得用二维数组才行；
#     另外不能先判断 dp[c - coin] != inf 再算，直接 min 上去、最后统一判 inf 更省事。

from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        # 枚举每种硬币
        for coin in coins:
            # 正序枚举背包装载重量
            for c in range(coin, amount + 1):
                dp[c] = min(dp[c], dp[c - coin] + 1)

        if dp[amount] != float('inf'):
            return dp[amount]
        return -1