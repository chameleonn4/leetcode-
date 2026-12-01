# 146. LRU Cache / LRU 缓存
# 难度：中等    语言：Python3    日期：2026-12-02
# 链接：https://leetcode.cn/problems/lru-cache/
# 思路：哈希表 + 双向链表，两个结构各管一头。
#       哈希表 key -> 链表节点，用来 O(1) 找到某个 key 对应的节点；
#       双向链表按"最近使用 -> 最久未使用"排列：表头是刚被访问过的，表尾是最久没用的。
#       get / put 命中已有 key 时，把节点移到表头（最近使用）；put 插入新 key 且缓存已满时，
#       删掉表尾节点（最久未使用），并同步从哈希表里删掉。
#       链表两端加虚拟节点（不存数据），插入表头、删除表尾都不用特判空表。
# 复杂度：get / put 平均 O(1)（Python 字典均摊 O(1)，链表操作 O(1)），空间 O(capacity)


class ListNode:
    """双向链表节点"""
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        # 哈希表：key -> 节点
        self.hash_map = {}
        # 虚拟头节点和尾节点
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _add_to_head(self, node):
        """将节点添加到链表头部"""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _remove_node(self, node):
        """从链表中删除节点"""
        node.prev.next = node.next
        node.next.prev = node.prev

    def _move_to_head(self, node):
        """将节点移动到链表头部"""
        self._remove_node(node)
        self._add_to_head(node)

    def _remove_tail(self):
        """删除链表尾部节点"""
        last_node = self.tail.prev
        self._remove_node(last_node)
        return last_node

    def get(self, key: int) -> int:
        if key in self.hash_map:
            # 节点存在，移动到头部
            node = self.hash_map[key]
            self._move_to_head(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.hash_map:
            # 节点存在，更新值并移动到头部
            node = self.hash_map[key]
            node.value = value
            self._move_to_head(node)
        else:
            # 节点不存在，创建新节点
            new_node = ListNode(key, value)
            if self.size >= self.capacity:
                # 缓存已满，删除尾部节点
                tail_node = self._remove_tail()
                del self.hash_map[tail_node.key]
                self.size -= 1

            # 添加新节点到头部
            self.hash_map[key] = new_node
            self._add_to_head(new_node)
            self.size += 1


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
