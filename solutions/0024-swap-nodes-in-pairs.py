# 24. Swap Nodes in Pairs / 两两交换链表中的节点
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/swap-nodes-in-pairs/
# 思路：迭代 + 哨兵结点（dummy）。用 pre 记住当前这一对的前驱，left / right 是这一对的两个结点。
#       交换三步：pre.next = right（前驱指向第二个）、left.next = right.next（第一个接上原来的后继）、
#       right.next = left（第二个指向第一个）。交换完 pre 挪到 left（即这一对的尾巴，
#       也是下一对的前驱），left / right 各前进一格。
#       返回头单独处理：第一对交换完之后，真正的头是 right，所以用 if pre is dummy 判断，
#       在第一轮把 res 修正成 right。
# 复杂度：时间 O(n)，空间 O(1)
# 坑：只有 0 个或 1 个结点时 right 会是 None，进不了循环，必须靠开头的 if not head or not head.next
#     直接返回；否则 head.next 会 AttributeError。
# 坑：更新 left / right 时必须先 left = left.next，再取 right = left.next，
#     不能颠倒，否则 left 还是旧值、right 会取到自己身上。


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head

        # 哨兵 dummy，用来统一处理：保存每一对的前驱
        dummy = ListNode()
        dummy.next = head
        pre = dummy         # pre: left 和 right 的前驱节点
        res = dummy.next    # 最后要修正返回值，先占位

        left = head         # left: 一对里第一个
        right = head.next   # right: 一对里第二个

        while left and right:
            # 交换 left、right
            pre.next = right
            left.next = right.next
            right.next = left

            # 更新返回头：第一对交换完成后，头就是 right
            if pre is dummy:
                res = right

            # 往后挪，准备下一组
            pre = left
            left = left.next
            right = left.next if left else None
        return res