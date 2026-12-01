# 41. First Missing Positive / 缺失的第一个正数
# 难度：困难    语言：Python3    日期：2026-12-01
# 链接：https://leetcode.cn/problems/first-missing-positive/
# 思路：原地置换（循环排序 / 哈希表法）。n 个位置最多放下 n 个不同的数，
#       所以答案一定在 1 ~ n+1 之间，只需要关心 1 ~ n 这些数：
#       把数值 x 放到下标 x-1 上，放好之后 nums[i] == i+1 就说明 i+1 出现过。
#       从头遍历数组，若当前值 v 满足 1 <= v < n 且 nums[v-1] != v，就把 v 换到下标 v-1；
#       换过去之后，原来下标 v-1 上的那个数可能也需要归位，所以用 while 一直交换下去，
#       直到当前值已经就位，或者不合法（负数、0、>= n）为止。
#       最后再扫一遍：第一个满足 nums[i] != i+1 的 i，答案就是 i+1；
#       如果全都对得上，说明 1 ~ n 都出现过，答案就是 n+1。
# 复杂度：时间 O(n)（每次交换都让一个数就位，总交换次数不超过 n），空间 O(1)（直接改原数组）
# 注意：while 条件里的 `nums[i] != nums[nums[i]-1]` 是防死循环的关键——
#       它表示"v 已经在它该在的位置上"，此时不再交换。


class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)
        for i in range(n):
            # 从头遍历：如果是负数，跳过；如果是正数，将第 i 个数放到第 nums[i]-1 的位置上，
            # 然后将原先 nums[i]-1 的位置上的数放到 nums[nums[i]-1]-1 上，这样嵌套，
            # 直到找到值为 i+1 的数放到了 i 上就停止。
            while 1 <= nums[i] < n and nums[i] != nums[nums[i] - 1]:
                x = nums[i]
                nums[i], nums[x - 1] = nums[x - 1], nums[i]
        # 置换之后找第一个 nums[i] != i+1 的，就是要的答案
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        # 当 1 ~ n 都在数组中时，直接返回 n+1
        return n + 1
