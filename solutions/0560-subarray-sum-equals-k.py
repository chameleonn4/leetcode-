# 560. Subarray Sum Equals K / 和为 K 的子数组
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/subarray-sum-equals-k/
# 思路：前缀和 + 哈希表。子数组 nums[i..j] 的和 = pre_sum[j] - pre_sum[i-1]，
#       要让这个差等于 k，只要「之前出现过的某个前缀和」等于 pre_sum - k。
#       于是边遍历边把「前缀和 -> 出现次数」记进字典：走到当前元素时，先查 pre_sum - k
#       在字典里出现过几次，就新发现几个以当前位置结尾的合法子数组；查完再把当前前缀和登记进去。
#       字典初始放 {0: 1}，代表「空前缀」出现一次，这样从下标 0 开始的子数组也能被算到。
# 复杂度：时间 O(n)，空间 O(n)
# 坑：必须先查再登记。顺序反了会把「当前前缀和自己」算进去，等于把长度 0 的子数组当成答案
#     （k = 0 时会多算）。
# 坑：这里不能往「前缀和单调、双指针滑动窗口」上想——数组里可能有负数，窗口和不是单调的。


class Solution:
    def subarraySum(self, nums, k: int) -> int:
        # pre_dic: 记录前缀和出现的次数，一开始前缀和0出现1次
        pre_dic = {0: 1}
        pre_sum = 0     # 当前前缀和
        count = 0       # 答案：满足条件子数组数量

        for num in nums:
            pre_sum += num      # 更新前缀和

            # 如果之前出现过 pre_sum - k，说明找到了对应子数组
            if (pre_sum - k) in pre_dic:
                count += pre_dic[pre_sum - k]

            # 把当前前缀和存入字典，次数+1
            if pre_sum in pre_dic:
                pre_dic[pre_sum] += 1
            else:
                pre_dic[pre_sum] = 1

        return count