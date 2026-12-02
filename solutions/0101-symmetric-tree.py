# 101. Symmetric Tree / 对称二叉树
# 难度：简单    语言：Python3    日期：2026-12-02
# 链接：https://leetcode.cn/problems/symmetric-tree/
# 思路：递归比较两棵"互为镜像"的子树，用 check(a, b) 同时看两个节点：
#       两边都是空 -> True（空树和空树互为镜像）；
#       只有一边是空 -> False（一棵子树有孩子、另一棵没有，结构不对称）；
#       值不同 -> False；值相同则继续比 a.left 与 b.right、a.right 与 b.left。
#       注意是"交叉"配对：左的左跟右的右比，左的右跟右的左比，而不是左右对位比较。
#       整棵树对称 <=> 根的左子树与右子树互为镜像，所以答案是 check(root.left, root.right)。
# 复杂度：时间 O(n)（每个节点只被访问常数次），空间 O(h)（h 为树高，递归栈）


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def check(a, b):
            if a is None and b is None:
                return True
            if a is None or b is None:
                return False
            return a.val == b.val and check(a.left, b.right) and check(a.right, b.left)

        return check(root.left, root.right)
