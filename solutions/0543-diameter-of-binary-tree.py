# 543. Diameter of Binary Tree / 二叉树的直径
# 难度：简单    语言：Python3    日期：2026-12-02
# 链接：https://leetcode.cn/problems/diameter-of-binary-tree/
# 思路：后序 DFS（递归求子树高度）。dfs(node) 返回以 node 为根的子树高度（边数）：
#       空节点高度为 0；否则高度 = max(左子树高度, 右子树高度) + 1。
#       直径 = 任意两点间最长路径的边数。路径若经过 node，最长的一条就是
#       "左子树最深路径 + 右子树最深路径"，即 left_height + right_height；
#       所以在回溯时用 self.ans 维护这个和的最大值。
#       直径可能完全不经过根，所以答案要在所有节点处取最大。
# 复杂度：时间 O(n)（每个节点访问一次），空间 O(h)（h 为树高，递归栈）


from typing import Optional


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.ans = 0

    def dfs(self, node):
        if not node:
            return 0
        left_height = self.dfs(node.left)          # 左子树高度
        right_height = self.dfs(node.right)        # 右子树高度
        self.ans = max(self.ans, left_height + right_height)   # 维护所有路径中的最大直径
        return max(left_height, right_height) + 1   # 返回该节点的高度 = 左右子树最大高度 + 1

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.dfs(root)
        return self.ans
