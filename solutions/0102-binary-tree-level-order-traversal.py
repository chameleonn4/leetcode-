# 102. Binary Tree Level Order Traversal / 二叉树的层序遍历
# 难度：中等    语言：Python3    日期：2026-12-02
# 链接：https://leetcode.cn/problems/binary-tree-level-order-traversal/
# 思路：BFS + 队列。队列里放待访问的节点，每轮先记下当前队列的长度 size，
#       这一轮只处理 size 个节点（它们恰好是同一层），把值收进 level，
#       再把它们的左右孩子按顺序塞回队列（先左后右）。
#       处理完 size 个节点后，这一层就遍历完了，把 level 放进 order，再开始下一层。
#       空树直接返回 []。
# 复杂度：时间 O(n)（每个节点进队出队各一次），空间 O(n)（队列最坏存一层的节点）


from typing import List


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode) -> List[List[int]]:
        if not root:
            return []
        queue = [root]
        order = []
        while queue:
            level = []
            size = len(queue)
            for _ in range(size):
                curr = queue.pop(0)
                level.append(curr.val)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            if level:
                order.append(level)
        return order
