# 42. Trapping Rain Water / 接雨水
# 难度：困难    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/trapping-rain-water/
# 思路：单调递减栈（存下标）。遍历每根柱子 i，只要它比栈顶柱子高，栈顶那根就成了「洼地底部」：
#       弹出来当 cur，此时栈顶是左挡板、i 是右挡板，这一格能接的水 =
#       (min(左挡板高, 右挡板高) - 洼地底部高) * 宽度，宽度 = 右挡板下标 - 左挡板下标 - 1。
#       一层一层往上填，弹出后如果栈空了说明左边没有挡板，这格水接不住，break。
#       算完再把 i 压栈，栈里始终是「高度递减」的下标序列。
# 复杂度：时间 O(n)（每个下标进栈出栈各一次），空间 O(n)（栈）
# 坑：while 里必须用 height[i] > height[stack[-1]] 严格大于；用 >= 会让相等高度提前弹出，
#     宽度虽然还能算对，但洼地被拆成了更窄的格子，容易漏算。
# 坑：水量按「横向一层一层」累加，water_height 是相对当前洼地底部的高度差，
#     不是相对地面的绝对高度，不要拿 i 位置的水位去乘整段宽度。


class Solution:
    def trap(self, height: list[int]) -> int:
        ans = 0
        stack = []  # 存下标，单调递减栈
        n = len(height)

        for i in range(n):
            # 只要栈不为空，并且当前柱子 > 栈顶柱子：出现洼地，可以接水
            while stack and height[i] > height[stack[-1]]:
                cur = stack.pop()       # 洼地底部的下标

                if not stack:
                    # 弹出之后栈空了，没有左挡板，没法接水
                    break

                left_idx = stack[-1]            # 左边挡板下标
                right_idx = i                   # 右边挡板下标

                # 水位高度：两边矮的那个，减去洼地本身高度
                water_height = min(height[left_idx], height[right_idx]) - height[cur]
                water_width = right_idx - left_idx - 1

                ans += water_height * water_width

            stack.append(i)
        return ans