# 139. Word Break / 单词拆分
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/word-break/
# 思路：动态规划。dp[i] 表示「s 的前 i 个字符能不能由字典里的单词拼出来」，dp[0] = True。
#       枚举终点 i，再枚举切分点 j（0 ≤ j < i）：只要 dp[j] 为真、且 s[j:i] 本身是字典里的词，
#       就说明前 i 个字符可以被拼出来。
# 复杂度：时间 O(n² × 子串查找开销)，空间 O(n)
# 坑：s == "" 不会出现（题目保证非空），但内层 j 的范围要写 range(i)，写 range(size) 会把
#     空串 s[i:i] 也算进去，逻辑上多此一举；wordDict 用 list 时 in 是 O(n)，改成 set 会更快。

from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        size = len(s)
        dp = [False for _ in range(size + 1)]
        dp[0] = True
        for i in range(size + 1):
            for j in range(i):
                if dp[j] and s[j: i] in wordDict:
                    dp[i] = True
        return dp[size]