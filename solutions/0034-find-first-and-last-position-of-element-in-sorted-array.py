# 34. Find First and Last Position of Element in Sorted Array / 在排序数组中查找元素的第一个和最后一个位置
# 难度：中等    语言：Python3    日期：2026-12-08
# 链接：https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/
# 思路：两次二分，各求一个边界。
#       找左边界：命中后不立刻返回，而是把 right = mid - 1 继续往左搜，
#                 这样最后一次命中的 mid 就是 target 第一次出现的位置；
#       找右边界：命中后把 left = mid + 1 继续往右搜，
#                 最后一次命中的 mid 就是 target 最后一次出现的位置。
#       两次都没命中，说明数组里没有 target，返回 [-1, -1]。
# 复杂度：时间 O(log n)（两次二分），空间 O(1)
# 坑：二分时不能一命中就 return，那样只能拿到某个位置的 target，拿不到首尾边界。


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        error = [-1, -1]
        if n == 0:
            return error

        # 找左边界 res_left
        res_left = -1
        left, right = 0, n - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                res_left = mid
                right = mid - 1     # 找到后继续往左搜，找第一个
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        # 找右边界 res_right
        res_right = -1
        left, right = 0, n - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                res_right = mid
                left = mid + 1      # 找到后继续往右搜，找最后一个
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return [res_left, res_right]
