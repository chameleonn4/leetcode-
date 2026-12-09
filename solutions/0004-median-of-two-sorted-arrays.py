# 4. Median of Two Sorted Arrays / 寻找两个正序数组的中位数
# 难度：困难    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/median-of-two-sorted-arrays/
# 思路：二分切割。把两个数组各自切成「左半 + 右半」，让左边一共放 k = (m+n+1)//2 个元素，
#       只要满足「左半的最大值 <= 右半的最小值」，这个切法就是合法的，中位数由
#       左半最大和右半最小算出：奇数个取左半最大，偶数个取两者平均。
#       只对较短的数组二分它的切割点 m1（长数组的切割点 m2 = k - m1 被唯一确定），
#       这样二分范围小、边界也少。
#       判断规则：nums1[m1] 是 nums1 右半第一个、nums2[m2-1] 是 nums2 左半最后一个，
#       若 nums1[m1] < nums2[m2-1] 说明 nums1 拿少了，切割点要右移（left = m1 + 1）；
#       否则说明拿够了或拿多了，往左收（right = m1）。
#       越界位置用 ±inf 兜底：m1 == 0 时左半没有 nums1 的元素，左半最大值取 -inf；
#       m1 == n1 时右半没有 nums1 的元素，右半最小值取 +inf。
# 复杂度：时间 O(log min(m, n))，空间 O(1)（递归只有一层，交换参数后立刻返回）
# 坑：切割点要能在 0 和 n1 两个端点取到，所以 right 初值是 n1、循环用 while left < right，
#     不能写成 right = n1 - 1，否则「全部元素都进左半」或「nums1 一个都不进左半」取不到。
# 坑：不用 ±inf 兜底的话，m1 == 0 或 m1 == n1 时会访问 nums1[-1]，静默取到最后一个元素，
#     结果错得莫名其妙。


from typing import List


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n1 = len(nums1)
        n2 = len(nums2)
        # 保证 nums1 是更短的那个数组，二分短数组，减少循环次数
        if n1 > n2:
            return self.findMedianSortedArrays(nums2, nums1)
        # k: 合并后，左边一共要放 k 个元素（奇数时，第 k 个就是中位数）
        k = (n1 + n2 + 1) // 2
        # 在 nums1 的 [0, n1] 范围内二分（切割点可以切在最前面/最后面）
        left = 0
        right = n1
        # 二分找合适的切割点 m1
        while left < right:
            # m1: nums1 左边拿 m1 个元素
            m1 = left + (right - left) // 2
            # m2: nums2 左边拿 m2 个元素，凑齐一共 k 个在左边
            m2 = k - m1
            # 判断规则：
            # nums1[m1] 是 nums1 右边第一个；nums2[m2 - 1] 是 nums2 左边最后一个
            # 如果 nums1 的右边第一个 < nums2 的左边最后一个
            # 代表 nums1 拿少了，需要多拿一点，切割往右移
            if nums1[m1] < nums2[m2 - 1]:
                left = m1 + 1
            else:
                # 拿多了或者刚好合适，切割往左收，保留 m1 作为候选
                right = m1
        # 循环结束，left == right，就是我们找到的 m1
        m1 = left
        m2 = k - m1
        # c1: 左边区域的最大值（奇数总数时，这个就是中位数）
        # 边界：m1 == 0 说明 nums1 左边一个都没拿，取负无穷
        val1_left = float('-inf') if m1 <= 0 else nums1[m1 - 1]
        val2_left = float('-inf') if m2 <= 0 else nums2[m2 - 1]
        c1 = max(val1_left, val2_left)
        # 总长度奇数：直接返回左边最大
        if (n1 + n2) % 2 == 1:
            return c1
        # c2: 右边区域的最小值，偶数时要 (c1 + c2) / 2
        # 边界：m1 >= n1 代表 nums1 全部拿左边了，右边没有数，取正无穷
        val1_right = float('inf') if m1 >= n1 else nums1[m1]
        val2_right = float('inf') if m2 >= n2 else nums2[m2]
        c2 = min(val1_right, val2_right)
        return (c1 + c2) / 2