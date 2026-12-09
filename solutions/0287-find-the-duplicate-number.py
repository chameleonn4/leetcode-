# 287. Find the Duplicate Number / 寻找重复数
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/find-the-duplicate-number/
# 思路：二分答案（在数值范围上二分，不是在数组下标上二分）。
#       数字都在 [1, n] 里，而数组长度是 n + 1，所以必有一个重复数。
#       猜一个数 mid，统计数组里 <= mid 的元素个数 cnt：
#       如果 cnt <= mid，说明 1..mid 里每个数最多出现一次，重复数一定比 mid 大，left = mid + 1；
#       否则重复数就在 [left, mid] 里，right = mid。
#       循环到 left == right 时 left 就是重复数。
# 复杂度：时间 O(n log n)（log n 轮，每轮 O(n) 统计），空间 O(1)
# 坑：题目要求不能修改数组、只能 O(1) 额外空间，所以不能用排序、哈希表、原地标记；
#     二分答案这条路只读数组，正好满足。
# 坑：cnt 和 mid 比，不是和区间长度比——统计的是「值 <= mid 的个数」，
#     区间长度在这里就等于 mid（因为值域从 1 开始）。


from typing import List


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        left = 1
        right = n - 1
        while left < right:
            mid = left + (right - left) // 2
            cnt = 0
            for num in nums:
                if num <= mid:
                    cnt += 1

            if cnt <= mid:
                left = mid + 1
            else:
                right = mid

        return left