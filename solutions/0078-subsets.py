# 78. Subsets / 子集
# 难度：中等    语言：Python3    日期：2026-12-02
# 链接：https://leetcode.cn/problems/subsets/
# 思路：回溯。res 初始放空集；path 维护当前已选的元素，
#       每层从 start 开始挑下一个元素，挑中后把 path 的快照（path[:]）追加进 res，
#       再递归到"只能往后选"的位置（i + 1），保证不重不漏；回溯时 path.pop() 撤销选择。
#       每选一个元素就多记一个子集（边走边记，而不是只在递归到底时才记），共 2^n 个子集。
# 复杂度：时间 O(n · 2^n)（共 2^n 个子集，每个复制 O(n)），空间 O(n)（递归栈 + path，不含输出）


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = [[]]
        path = []
        def backtracing(start):
            for i in range(start, len(nums)):
                if nums[i] not in path:
                    path.append(nums[i])
                    res.append(path[:])
                    backtracing(i+1)
                    path.pop()
        backtracing(0)
        return res
