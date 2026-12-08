# 74. Search a 2D Matrix / 搜索二维矩阵
# 难度：中等    语言：Python3    日期：2026-12-08
# 链接：https://leetcode.cn/problems/search-a-2d-matrix/
# 思路：把二维矩阵按行摊平成一个长度为 m*n 的一维数组。因为每行从左到右升序，
#       而且每行的第一个数大于上一行的最后一个数，所以摊平之后整体是有序的，
#       可以直接在摊平后的下标上做一次普通二分。
#       下标还原成行列：row = mid // n，col = mid % n（n 是列数）。
#       矩阵为空时直接返回 False。
# 复杂度：时间 O(log(m*n))，空间 O(1)
# 坑：变量名 m / n 容易看反——这里 m 是行数 len(matrix)，n 是列数 len(matrix[0])，
#     所以除以和取模的都是列数 n；写成 mid // m 会在行数 != 列数时算出越界下标。


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        if m == 0:
            return False
        n = len(matrix[0])
        left, right = 0, m*n-1
        while left <= right:
            mid = left + (right - left)//2
            row = mid // n
            col = mid % n
            if target == matrix[row][col]:
                return True
            elif target > matrix[row][col]:
                left = mid +1
            else:
                right = mid - 1
        return False
