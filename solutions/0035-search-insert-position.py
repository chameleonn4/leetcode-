# 35. Search Insert Position / 搜索插入位置
# 难度：简单    语言：Python3    日期：2026-12-02
# 链接：https://leetcode.cn/problems/search-insert-position/
# 思路：二分查找。在闭区间 [left, right] 里找 target：
#       mid = left + (right - left) // 2（避免 left + right 溢出）。
#       相等 -> 直接返回 mid；target > nums[mid] -> 目标在右半边，left = mid + 1；
#       否则目标在左半边，right = mid - 1。
#       循环结束时 left > right，说明没找到，left 左边都是比 target 小的数、
#       right 右边都是比 target 大的数，left 正是插入位置。
# 复杂度：时间 O(log n)，空间 O(1)


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n = len(nums)
        left, right = 0, n-1
        while left <= right:
            mid = left + (right - left)//2
            if target == nums[mid]:
                return mid
            elif target > nums[mid]:
                left = mid + 1
            else:
                target < nums[mid]
                right = mid -1
        return left
