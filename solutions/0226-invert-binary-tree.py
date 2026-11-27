# 226. Invert Binary Tree / 翻转二叉树
# 难度：简单    语言：Python3    日期：2026-11-27
# 链接：https://leetcode.cn/problems/invert-binary-tree/
# 思路：递归（DFS）。翻转一棵树 = 翻转它的左子树 + 翻转它的右子树 + 把左右子树对调。
#       先递归拿到左右子树翻转后的根 left / right，再一次性交换：
#       root.left = right，root.right = left，最后返回 root。
#       空树直接返回 None。
# 复杂度：时间 O(n)，空间 O(h)（h 为树高，递归栈）
# 坑：两条赋值语句不能连着写。先写 root.left = self.invertTree(root.right) 之后，
#     root.left 已经指向了"翻转过的右子树"，再写 root.right = self.invertTree(root.left)
#     就会把右子树翻第二次、原来的左子树直接丢失。所以先用 left / right 两个临时
#     变量接住结果，再一次性交换。


from typing import Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None
        left = self.invertTree(root.left)
        right = self.invertTree(root.right)
        root.left, root.right = right, left
        return root
