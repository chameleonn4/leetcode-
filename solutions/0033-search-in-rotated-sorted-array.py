# 33. Search in Rotated Sorted Array / 搜索旋转排序数组
# 难度：中等    语言：Python3    日期：2026-12-08
# 链接：https://leetcode.cn/problems/search-in-rotated-sorted-array/
# 思路：三次二分。
#       第一步：二分找出"断点" sep（数组最小值的下标）。旋转后的数组分两段，
#             左段 [0, sep-1] 的值都 >= nums[0]，右段 [sep, n-1] 的值都 < nums[0]，
#             所以 nums[mid] < nums[0] 这个条件对 mid 呈"假假真真"，用二分就能找到
#             第一个为真的位置；数组没有旋转时条件恒为假，sep 保持 0。
#       第二步：根据 target 和 nums[0] 的大小，选出 target 可能所在的那一段有序区间。
#       第三步：在选定的有序区间里做普通二分查找。
# 复杂度：时间 O(log n)（三段二分加起来仍是 O(log n)），空间 O(1)
# 坑：第二步必须单独处理 sep == 0（没旋转）的情况。否则当 target < nums[0] 时会落到
#     右段 [sep, n-1] = [0, n-1]，区间本身对，但当 target >= nums[0] 时会落到
#     [0, sep-1] = [0, -1] 这个空区间，明明有答案却返回 -1。


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        """
        三次二分：一次二分找分割点，然后两部分各自二分
        """
        n = len(nums)
        if n == 0:
            return -1
        error = -1

        # 第一步：二分找到断点 sep（最小值下标）
        left, right = 0, n - 1
        sep = 0
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] < nums[0]:
                sep = mid
                right = mid - 1
            else:
                left = mid + 1

        # 第二步：判断去哪一侧二分，修复 sep == 0 的情况
        if sep == 0:
            # 没有旋转，整个数组是一段有序区间
            l, r = 0, n - 1
        elif target >= nums[0]:
            # 目标在左段 [0, sep - 1]
            l, r = 0, sep - 1
        else:
            # 目标在右段 [sep, n - 1]
            l, r = sep, n - 1

        # 第三步：在选定区间二分搜索 target
        while l <= r:
            mid = l + (r - l) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1

        return error
