# 31. Next Permutation / 下一个排列
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/next-permutation/
# 思路：找「第一个能变大的位置」做交换，再把后面调整成最小。
#       从右往左找第一对 nums[i] < nums[j]（i < j）：
#       固定 i，在它右边找一个比它大的数 j 换上来，就能把字典序抬高一点点；
#       为了让抬高后的序列尽量小，交换完把 i 右边整段改成升序（改成最小值）。
#       代码里用 double 循环从右往左扫 i，内层从右往左扫 j，第一个满足 nums[i] < nums[j] 的
#       就是最靠右的可交换对；交换后用 sorted 重排后缀，等价于「反转逆序段」。
#       整个数组已经是最大排列（严格递减）时，任何 nums[i] < nums[j] 都不成立，
#       循环自然走完，最后 nums.sort() 把数组重排成升序，正好是题目要求的回到最小排列。
# 复杂度：时间 O(n^2)（最坏情况双层扫描）+ O(n log n) 排序；空间 O(n)（sorted 生成新列表）
#       标准写法是先找下降点、再从右找第一个更大的数、最后反转后缀，可做到 O(n) 且原地；
#       这里为了少写代码，用排序代替反转，结果一致（后缀本身就是递减的）。
# 坑：必须是严格 nums[i] < nums[j]，用 <= 的话遇到重复值会换到相等的数上，不是更大的排列。


from typing import List


class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        size = len(nums)
        for i in range(size - 1, -1, -1):
            for j in range(size - 1, i, -1):
                if nums[i] < nums[j]:
                    nums[i], nums[j] = nums[j], nums[i]
                    nums[i + 1: ] = sorted(nums[i + 1:])
                    return
        nums.sort()