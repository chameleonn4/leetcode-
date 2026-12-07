# 98. Validate Binary Search Tree / 验证二叉搜索树
# 难度：中等    语言：Python3    日期：2026-12-07
# 链接：https://leetcode.cn/problems/validate-binary-search-tree/
# 思路：递归 + 带上界和下界。check(root, min, max) 表示"当前节点的值必须严格大于
#       min、严格小于 max"。递归左子树时上界收紧为 root.val，递归右子树时下界收紧为
#       root.val；初始调用用 ±inf，相当于整棵树只有一个全局约束，根节点不受限。
#       节点为 None 说明这一侧没节点，直接算合法。
# 复杂度：时间 O(n)（每个节点访问一次），空间 O(h)（h 为树高，递归栈）
# 坑：只比较"父节点和子节点"是不够的，比如 [5,1,6,null,null,3,7]，3 挂在 6 的左边，
#       6 > 3 看着没错，但 3 比根节点 5 小，违反了"右子树所有值都大于根"的约束。
#       所以必须把祖先的上下界一路传下去。
# 坑：形参名 min / max 覆盖了内置函数名，这里没有用到内置版本，不影响运行。


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def check(root, min, max):
            if root == None:
                return True
            if root.val<=min or root.val>=max:
                return False
            return check(root.left, min, root.val) and check(root.right, root.val, max)
        return check(root, float('-inf'), float('inf'))
