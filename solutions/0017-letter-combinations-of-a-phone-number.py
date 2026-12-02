# 17. Letter Combinations of a Phone Number / 电话号码的字母组合
# 难度：中等    语言：Python3    日期：2026-12-02
# 链接：https://leetcode.cn/problems/letter-combinations-of-a-phone-number/
# 思路：回溯。按 digits 的每一位，枚举该数字对应字母集合里的每个字母，
#       拼出一个前缀后递归处理下一位；走到最后一位时把当前组合收进结果列表。
#       phone_dict 维护"数字 -> 字母"的映射（1 没有对应字母，题目也不会出现 1）。
#       深度优先地枚举"每一位选哪个字母"，天然就是笛卡尔积。
# 复杂度：时间 O(4^n · n)（每层最多 4 个字母、共 n 层，每层复制一次字符串），空间 O(n)（递归栈 + 当前组合）


from typing import List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        phone_dict = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        def backtrack(combination, index):
            if index == len(digits):
                combinations.append(combination)
            else:
                digit = digits[index]
                for letter in phone_dict[digit]:
                    backtrack(combination + letter, index + 1)

        combinations = list()
        backtrack("", 0)
        return combinations
