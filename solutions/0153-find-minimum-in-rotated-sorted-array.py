# 153. Find Minimum in Rotated Sorted Array / 寻找旋转排序数组中的最小值
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/
# 思路：二分。旋转后的数组是"两段升序"，最小值就是右段的第一个元素，它的特征是
#       "第一个小于 nums[0] 的位置"。因为 nums[0] 一定落在左段，所以
#       「nums[i] < nums[0]」这个条件从左到右是 假…假 真…真，可以用二分找第一个真。
#       mid 满足条件就把 right 收到 mid（mid 本身可能是答案，不能丢），
#       不满足就把 left 推到 mid + 1。循环结束时 left 就是最小值下标。
# 复杂度：时间 O(log n)，空间 O(1)
# 坑：数组完全没有旋转时（nums[-1] > nums[0]）上面的条件恒为假，left 会一路走到 n-1，
#     返回 nums[n-1] 就错了，所以要先单独判掉"整体升序"这一种情况。
# 坑：二分用 while left < right + right = mid 的写法，区间是左闭右闭、答案始终留在
#     区间里；如果写成 while left <= right 再用 mid ± 1 收区间，容易漏掉候选。


class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)
        left, right = 0, n - 1
        if n == 1:
            return nums[0]
        # 数组没有旋转，整体升序，最小值就是第一个
        if nums[-1] > nums[0]:
            return nums[0]

        target_base = nums[0]
        # 找第一个小于 target_base 的位置
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] < target_base:
                # mid 候选，保留，继续往左搜更小的下标
                right = mid
            else:
                # nums[mid] > target_base，在左大段，往右走
                left = mid + 1
        return nums[left]