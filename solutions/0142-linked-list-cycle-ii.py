# 142. Linked List Cycle II / 环形链表 II
# 难度：中等    语言：Python3    日期：2026-12-09
# 链接：https://leetcode.cn/problems/linked-list-cycle-ii/
# 思路：快慢指针（Floyd 判圈）+ 二次相遇找入环点。
#       阶段一：slow 走一步、fast 走两步，无环时 fast 先走到 None；有环则两者必在环内相遇。
#       阶段二：设头到入环点的距离为 a、入环点到相遇点为 b、相遇点绕回入环点为 c，
#       相遇时 slow 走了 a + b，fast 走了 a + b + k(b + c)（k >= 1），又因 fast = 2 * slow，
#       可推出 a = c + (k-1)(b+c)，也就是说「从头走 a 步」和「从相遇点走 a 步」
#       会同时落在入环点。于是让 ans 从头、slow 从相遇点同速前进，相遇处即入环点。
# 复杂度：时间 O(n)（两阶段都是线性），空间 O(1)
# 坑：阶段一必须用 while True + 先判 fast / fast.next 是否为空，再移动指针；
#     如果先移动再判空，fast.next.next 会 AttributeError。


from typing import Optional


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow, fast = head, head
        while True:
            if not fast or not fast.next:
                return None
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break
        ans = head
        while ans != slow:
            ans = ans.next
            slow = slow.next
        return ans