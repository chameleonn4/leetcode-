# 108. Convert Sorted Array to Binary Search Tree / 将有序数组转换为二叉搜索树
# 难度：简单    语言：Python3    日期：2026-12-07
# 链接：https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/
# 思路：分治（递归建树）。数组已经升序，取区间 [left, right] 的中点 mid 作为根节点，
#       左半段递归建成左子树，右半段递归建成右子树。
#       因为数组有序，左半段的值一定都小于 root、右半段都大于 root，天然满足 BST 性质；
#       取中点（而不是取首元素）能让树保持平衡，高度只有 O(log n)。
#       区间为空（left > right）时返回 None，表示这一侧没有子树。
# 复杂度：时间 O(n)（每个元素恰好建一个节点），空间 O(log n)（递归栈，平衡树高度）
# 坑：mid 写成 left + (right - left)//2 而不是 (left + right)//2，是为了避免
#     其他语言里下标相加溢出；Python 没这个风险，但写法统一也挺好。


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def build(left, right):
            if left>right:
                return
            mid = left + (right - left)//2
            root = TreeNode(nums[mid])
            root.left = build(left, mid-1)
            root.right = build(mid+1, right)
            return root
        return build(0,len(nums)-1)
