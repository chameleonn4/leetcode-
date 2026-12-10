# LeetCode 刷题记录

> 记录题号与代码

记录我的 LeetCode 刷题过程。每道题的代码放在 `solutions/` 目录下，题号与文件一一对应，并按题目记录在下面的索引表里。

- **仓库地址**：<https://github.com/chameleonn4/leetcode->
- **已刷题目**：70 题（简单 26、中等 41、困难 3，持续更新中）
- **使用语言**：Python3

## 题目索引

| # | 题目 | 难度 | 语言 | 思路 | 代码 | 日期 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [两数之和](https://leetcode.cn/problems/two-sum/) | 简单 | Python3 | 哈希表 | [0001-two-sum.py](solutions/0001-two-sum.py) | 2026-10-07 |
| 2 | [两数相加](https://leetcode.cn/problems/add-two-numbers/) | 中等 | Python3 | 哑结点 + 逐位相加 | [0002-add-two-numbers.py](solutions/0002-add-two-numbers.py) | 2026-10-08 |
| 3 | [无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) | 中等 | Python3 | 滑动窗口 + 哈希表 | [0003-longest-substring-without-repeating-characters.py](solutions/0003-longest-substring-without-repeating-characters.py) | 2026-10-16 |
| 4 | [寻找两个正序数组的中位数](https://leetcode.cn/problems/median-of-two-sorted-arrays/) | 困难 | Python3 | 二分切割（对短数组二分切割点，用 ±inf 兜底边界） | [0004-median-of-two-sorted-arrays.py](solutions/0004-median-of-two-sorted-arrays.py) | 2026-12-09 |
| 16 | [最接近的三数之和](https://leetcode.cn/problems/3sum-closest/) | 中等 | Python3 | 排序 + 双指针 | [0016-3sum-closest.py](solutions/0016-3sum-closest.py) | 2026-10-08 |
| 17 | [电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) | 中等 | Python3 | 回溯（按位枚举字母，深度优先展开） | [0017-letter-combinations-of-a-phone-number.py](solutions/0017-letter-combinations-of-a-phone-number.py) | 2026-12-02 |
| 20 | [有效的括号](https://leetcode.cn/problems/valid-parentheses/) | 简单 | Python3 | 栈 | [0020-valid-parentheses.py](solutions/0020-valid-parentheses.py) | 2026-10-12 |
| 21 | [合并两个有序链表](https://leetcode.cn/problems/merge-two-sorted-lists/) | 简单 | Python3 | 哑结点 + 尾指针逐个比较 | [0021-merge-two-sorted-lists.py](solutions/0021-merge-two-sorted-lists.py) | 2026-10-29 |
| 24 | [两两交换链表中的节点](https://leetcode.cn/problems/swap-nodes-in-pairs/) | 中等 | Python3 | 迭代 + 哨兵结点（三根指针完成一对交换） | [0024-swap-nodes-in-pairs.py](solutions/0024-swap-nodes-in-pairs.py) | 2026-12-09 |
| 26 | [删除有序数组中的重复项](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/) | 简单 | Python3 | 快慢指针 | [0026-remove-duplicates-from-sorted-array.py](solutions/0026-remove-duplicates-from-sorted-array.py) | 2026-10-08 |
| 27 | [移除元素](https://leetcode.cn/problems/remove-element/) | 简单 | Python3 | 快慢指针 | [0027-remove-element.py](solutions/0027-remove-element.py) | 2026-10-08 |
| 28 | [找出字符串中第一个匹配项的下标](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string/) | 简单 | Python3 | 朴素匹配（双指针） | [0028-find-the-index-of-the-first-occurrence-in-a-string.py](solutions/0028-find-the-index-of-the-first-occurrence-in-a-string.py) | 2026-10-10 |
| 31 | [下一个排列](https://leetcode.cn/problems/next-permutation/) | 中等 | Python3 | 从右往左找可交换对，交换后把后缀重排成升序 | [0031-next-permutation.py](solutions/0031-next-permutation.py) | 2026-12-09 |
| 33 | [搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array/) | 中等 | Python3 | 三次二分（先找断点，再在选中的有序段里二分） | [0033-search-in-rotated-sorted-array.py](solutions/0033-search-in-rotated-sorted-array.py) | 2026-12-08 |
| 34 | [在排序数组中查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | 中等 | Python3 | 两次二分分别求左右边界（命中后不返回，继续往一侧搜） | [0034-find-first-and-last-position-of-element-in-sorted-array.py](solutions/0034-find-first-and-last-position-of-element-in-sorted-array.py) | 2026-12-08 |
| 35 | [搜索插入位置](https://leetcode.cn/problems/search-insert-position/) | 简单 | Python3 | 二分查找（找到返回下标，否则返回插入位置） | [0035-search-insert-position.py](solutions/0035-search-insert-position.py) | 2026-12-02 |
| 36 | [有效的数独](https://leetcode.cn/problems/valid-sudoku/) | 中等 | Python3 | 一遍遍历 + 行/列/宫三个哈希表 | [0036-valid-sudoku.py](solutions/0036-valid-sudoku.py) | 2026-10-20 |
| 41 | [缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/) | 困难 | Python3 | 原地置换（把值 x 放到下标 x-1） | [0041-first-missing-positive.py](solutions/0041-first-missing-positive.py) | 2026-12-01 |
| 42 | [接雨水](https://leetcode.cn/problems/trapping-rain-water/) | 困难 | Python3 | 单调递减栈（逐层弹出洼地，按左右挡板算水量） | [0042-trapping-rain-water.py](solutions/0042-trapping-rain-water.py) | 2026-12-09 |
| 45 | [跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/) | 中等 | Python3 | 贪心 + BFS 分层（end / max_pos） | [0045-jump-game-ii.py](solutions/0045-jump-game-ii.py) | 2026-10-28 |
| 48 | [旋转图像](https://leetcode.cn/problems/rotate-image/) | 中等 | Python3 | 转置 + 翻转每行 | [0048-rotate-image.py](solutions/0048-rotate-image.py) | 2026-10-10 |
| 53 | [最大子数组和](https://leetcode.cn/problems/maximum-subarray/) | 中等 | Python3 | Kadane 动态规划（滚动记录连续和） | [0053-maximum-subarray.py](solutions/0053-maximum-subarray.py) | 2026-10-25 |
| 55 | [跳跃游戏](https://leetcode.cn/problems/jump-game/) | 中等 | Python3 | 贪心（维护能到达的最远位置 far） | [0055-jump-game.py](solutions/0055-jump-game.py) | 2026-10-28 |
| 56 | [合并区间](https://leetcode.cn/problems/merge-intervals/) | 中等 | Python3 | 按左端点排序 + 一次扫描合并 | [0056-merge-intervals.py](solutions/0056-merge-intervals.py) | 2026-10-25 |
| 70 | [爬楼梯](https://leetcode.cn/problems/climbing-stairs/) | 简单 | Python3 | 动态规划（dp[i] = dp[i-1] + dp[i-2]） | [0070-climbing-stairs.py](solutions/0070-climbing-stairs.py) | 2026-10-29 |
| 74 | [搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix/) | 中等 | Python3 | 矩阵摊平成一维后直接二分（row = mid // 列数，col = mid % 列数） | [0074-search-a-2d-matrix.py](solutions/0074-search-a-2d-matrix.py) | 2026-12-08 |
| 75 | [颜色分类](https://leetcode.cn/problems/sort-colors/) | 中等 | Python3 | 荷兰国旗三指针（left / right / index） | [0075-sort-colors.py](solutions/0075-sort-colors.py) | 2026-10-28 |
| 78 | [子集](https://leetcode.cn/problems/subsets/) | 中等 | Python3 | 回溯（DFS 枚举所有子集，path[:] 存快照） | [0078-subsets.py](solutions/0078-subsets.py) | 2026-12-02 |
| 88 | [合并两个有序数组](https://leetcode.cn/problems/merge-sorted-array/) | 简单 | Python3 | 双指针 + 临时数组 | [0088-merge-sorted-array.py](solutions/0088-merge-sorted-array.py) | 2026-10-12 |
| 94 | [二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/) | 简单 | Python3 | 递归 DFS（左 → 根 → 右） | [0094-binary-tree-inorder-traversal.py](solutions/0094-binary-tree-inorder-traversal.py) | 2026-10-25 |
| 98 | [验证二叉搜索树](https://leetcode.cn/problems/validate-binary-search-tree/) | 中等 | Python3 | 递归 + 上下界约束（把祖先的界限一路传下去） | [0098-validate-binary-search-tree.py](solutions/0098-validate-binary-search-tree.py) | 2026-12-07 |
| 102 | [二叉树的层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal/) | 中等 | Python3 | BFS + 队列（每轮固定处理当前层的节点数） | [0102-binary-tree-level-order-traversal.py](solutions/0102-binary-tree-level-order-traversal.py) | 2026-12-02 |
| 101 | [对称二叉树](https://leetcode.cn/problems/symmetric-tree/) | 简单 | Python3 | 递归比较镜像子树（左右交叉配对） | [0101-symmetric-tree.py](solutions/0101-symmetric-tree.py) | 2026-12-02 |
| 104 | [二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree/) | 简单 | Python3 | 递归 DFS（左右取较大 +1） | [0104-maximum-depth-of-binary-tree.py](solutions/0104-maximum-depth-of-binary-tree.py) | 2026-10-20 |
| 108 | [将有序数组转换为二叉搜索树](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/) | 简单 | Python3 | 分治（取中点为根，递归建左右子树） | [0108-convert-sorted-array-to-binary-search-tree.py](solutions/0108-convert-sorted-array-to-binary-search-tree.py) | 2026-12-07 |
| 118 | [杨辉三角](https://leetcode.cn/problems/pascals-triangle/) | 简单 | Python3 | 二维 DP（首尾置 1，中间是左上+右上） | [0118-pascals-triangle.py](solutions/0118-pascals-triangle.py) | 2026-10-29 |
| 121 | [买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) | 简单 | Python3 | 一次遍历维护历史最低价 | [0121-best-time-to-buy-and-sell-stock.py](solutions/0121-best-time-to-buy-and-sell-stock.py) | 2026-10-27 |
| 136 | [只出现一次的数字](https://leetcode.cn/problems/single-number/) | 简单 | Python3 | 异或（成对的数互相抵消） | [0136-single-number.py](solutions/0136-single-number.py) | 2026-10-28 |
| 139 | [单词拆分](https://leetcode.cn/problems/word-break/) | 中等 | Python3 | 动态规划（dp[i] 表示前 i 个字符能否拼出，枚举切分点 j） | [0139-word-break.py](solutions/0139-word-break.py) | 2026-12-09 |
| 141 | [环形链表](https://leetcode.cn/problems/linked-list-cycle/) | 简单 | Python3 | 哈希表记录访问过的结点 | [0141-linked-list-cycle.py](solutions/0141-linked-list-cycle.py) | 2026-10-29 |
| 142 | [环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii/) | 中等 | Python3 | 快慢指针判圈 + 从头与相遇点同速前进找入环点 | [0142-linked-list-cycle-ii.py](solutions/0142-linked-list-cycle-ii.py) | 2026-12-09 |
| 146 | [LRU 缓存](https://leetcode.cn/problems/lru-cache/) | 中等 | Python3 | 哈希表 + 双向链表（命中移到表头，满则淘汰表尾） | [0146-lru-cache.py](solutions/0146-lru-cache.py) | 2026-12-02 |
| 152 | [乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/) | 中等 | Python3 | 双状态 DP（同时维护以 i 结尾的最大/最小乘积，负数翻盘） | [0152-maximum-product-subarray.py](solutions/0152-maximum-product-subarray.py) | 2026-12-09 |
| 153 | [寻找旋转排序数组中的最小值](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/) | 中等 | Python3 | 二分找第一个小于 nums[0] 的位置（先判掉未旋转的情况） | [0153-find-minimum-in-rotated-sorted-array.py](solutions/0153-find-minimum-in-rotated-sorted-array.py) | 2026-12-09 |
| 155 | [最小栈](https://leetcode.cn/problems/min-stack/) | 中等 | Python3 | 辅助栈（同步记录当前最小值） | [0155-min-stack.py](solutions/0155-min-stack.py) | 2026-10-25 |
| 169 | [多数元素](https://leetcode.cn/problems/majority-element/) | 简单 | Python3 | 哈希表计数（过半立即返回） | [0169-majority-element.py](solutions/0169-majority-element.py) | 2026-10-28 |
| 189 | [轮转数组](https://leetcode.cn/problems/rotate-array/) | 中等 | Python3 | 三次反转（整体 + 前 k + 后 n-k） | [0189-rotate-array.py](solutions/0189-rotate-array.py) | 2026-10-25 |
| 198 | [打家劫舍](https://leetcode.cn/problems/house-robber/) | 中等 | Python3 | 一维 DP（偷 or 不偷，dp[i] = max(dp[i-2]+nums[i-1], dp[i-1])） | [0198-house-robber.py](solutions/0198-house-robber.py) | 2026-12-09 |
| 200 | [岛屿数量](https://leetcode.cn/problems/number-of-islands/) | 中等 | Python3 | DFS 遍历 + 原地标记（访问过的 '1' 改成 '0'） | [0200-number-of-islands.py](solutions/0200-number-of-islands.py) | 2026-11-27 |
| 219 | [存在重复元素 II](https://leetcode.cn/problems/contains-duplicate-ii/) | 简单 | Python3 | 哈希表维护长度 k 的滑动窗口 | [0219-contains-duplicate-ii.py](solutions/0219-contains-duplicate-ii.py) | 2026-10-20 |
| 226 | [翻转二叉树](https://leetcode.cn/problems/invert-binary-tree/) | 简单 | Python3 | 递归 DFS（翻转左右子树后对调） | [0226-invert-binary-tree.py](solutions/0226-invert-binary-tree.py) | 2026-11-27 |
| 234 | [回文链表](https://leetcode.cn/problems/palindrome-linked-list/) | 简单 | Python3 | 转数组后首尾比较 | [0234-palindrome-linked-list.py](solutions/0234-palindrome-linked-list.py) | 2026-10-12 |
| 238 | [除了自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self/) | 中等 | Python3 | 前缀积 × 后缀积（禁用除法） | [0238-product-of-array-except-self.py](solutions/0238-product-of-array-except-self.py) | 2026-10-29 |
| 279 | [完全平方数](https://leetcode.cn/problems/perfect-squares/) | 中等 | Python3 | 完全背包（平方数当物品，容量从小到大遍历） | [0279-perfect-squares.py](solutions/0279-perfect-squares.py) | 2026-12-09 |
| 287 | [寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number/) | 中等 | Python3 | 二分答案（统计 <= mid 的个数，判断重复数落在哪半边） | [0287-find-the-duplicate-number.py](solutions/0287-find-the-duplicate-number.py) | 2026-12-09 |
| 300 | [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) | 中等 | Python3 | 动态规划 O(n²)（dp[i] 表示以 nums[i] 结尾的 LIS 长度） | [0300-longest-increasing-subsequence.py](solutions/0300-longest-increasing-subsequence.py) | 2026-12-09 |
| 322 | [零钱兑换](https://leetcode.cn/problems/coin-change/) | 中等 | Python3 | 完全背包（外层硬币、内层金额正序，取 min 凑出 amount） | [0322-coin-change.py](solutions/0322-coin-change.py) | 2026-12-09 |
| 349 | [两个数组的交集](https://leetcode.cn/problems/intersection-of-two-arrays/) | 简单 | Python3 | 排序 + 双指针（利用有序天然去重） | [0349-intersection-of-two-arrays.py](solutions/0349-intersection-of-two-arrays.py) | 2026-10-16 |
| 394 | [字符串解码](https://leetcode.cn/problems/decode-string/) | 中等 | Python3 | 双栈（外层字符串 + 重复次数） | [0394-decode-string.py](solutions/0394-decode-string.py) | 2026-10-27 |
| 416 | [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) | 中等 | Python3 | 0/1 背包（和为奇数直接否，内层金额倒序凑 total/2） | [0416-partition-equal-subset-sum.py](solutions/0416-partition-equal-subset-sum.py) | 2026-12-09 |
| 455 | [分发饼干](https://leetcode.cn/problems/assign-cookies/) | 简单 | Python3 | 贪心 + 双指针（小饼干喂小胃口） | [0455-assign-cookies.py](solutions/0455-assign-cookies.py) | 2026-10-20 |
| 509 | [斐波那契数](https://leetcode.cn/problems/fibonacci-number/) | 简单 | Python3 | 按定义递归（进阶可改迭代） | [0509-fibonacci-number.py](solutions/0509-fibonacci-number.py) | 2026-10-20 |
| 543 | [二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree/) | 简单 | Python3 | 后序 DFS 求高度（左右子树高度之和即过该节点的最长路径） | [0543-diameter-of-binary-tree.py](solutions/0543-diameter-of-binary-tree.py) | 2026-12-02 |
| 560 | [和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/) | 中等 | Python3 | 前缀和 + 哈希表（先查 pre_sum-k 再登记当前前缀和） | [0560-subarray-sum-equals-k.py](solutions/0560-subarray-sum-equals-k.py) | 2026-12-09 |
| 622 | [设计循环队列](https://leetcode.cn/problems/design-circular-queue/) | 中等 | Python3 | 多开一格 + 取模区分空/满 | [0622-design-circular-queue.py](solutions/0622-design-circular-queue.py) | 2026-10-12 |
| 686 | [重复叠加字符串匹配](https://leetcode.cn/problems/repeated-string-match/) | 中等 | Python3 | KMP 跑在 a 的无限重复串上（[图解](notes/0686-KMP回退原理图解.png)） | [0686-repeated-string-match.py](solutions/0686-repeated-string-match.py) | 2026-10-12 |
| 739 | [每日温度](https://leetcode.cn/problems/daily-temperatures/) | 中等 | Python3 | 单调递减栈（存还没等到更高温度的下标） | [0739-daily-temperatures.py](solutions/0739-daily-temperatures.py) | 2026-10-25 |
| 763 | [划分字母区间](https://leetcode.cn/problems/partition-labels/) | 中等 | Python3 | 贪心（记录每个字母最后出现的位置） | [0763-partition-labels.py](solutions/0763-partition-labels.py) | 2026-10-28 |
| 912 | [排序数组](https://leetcode.cn/problems/sort-array/) | 中等 | Python3 | 随机基准 + 三路快排（[图解](notes/0912-三路快排分区图解.png)） | [0912-sort-array.py](solutions/0912-sort-array.py) | 2026-10-10 |
| 1122 | [数组的相对排序](https://leetcode.cn/problems/relative-sort-array/) | 简单 | Python3 | 计数排序（下标即值，剩余自动升序） | [1122-relative-sort-array.py](solutions/1122-relative-sort-array.py) | 2026-10-16 |

## 目录结构

```
leetcode-/
├── README.md                  # 本文件：题目索引 + 上传流程
├── .gitignore                 # 忽略 __pycache__ 等无关文件
├── notes/                     # 题目图解
│   ├── 0686-KMP回退原理图解.png
│   ├── 0686-重复叠加字符串匹配图解.png
│   └── 0912-三路快排分区图解.png
└── solutions/                 # 所有题解代码
    ├── 0001-two-sum.py
    ├── 0002-add-two-numbers.py
    ├── 0003-longest-substring-without-repeating-characters.py
    ├── 0004-median-of-two-sorted-arrays.py
    ├── 0016-3sum-closest.py
    ├── 0017-letter-combinations-of-a-phone-number.py
    ├── 0020-valid-parentheses.py
    ├── 0021-merge-two-sorted-lists.py
    ├── 0024-swap-nodes-in-pairs.py
    ├── 0026-remove-duplicates-from-sorted-array.py
    ├── 0027-remove-element.py
    ├── 0028-find-the-index-of-the-first-occurrence-in-a-string.py
    ├── 0031-next-permutation.py
    ├── 0033-search-in-rotated-sorted-array.py
    ├── 0034-find-first-and-last-position-of-element-in-sorted-array.py
    ├── 0035-search-insert-position.py
    ├── 0036-valid-sudoku.py
    ├── 0041-first-missing-positive.py
    ├── 0042-trapping-rain-water.py
    ├── 0045-jump-game-ii.py
    ├── 0048-rotate-image.py
    ├── 0053-maximum-subarray.py
    ├── 0055-jump-game.py
    ├── 0056-merge-intervals.py
    ├── 0070-climbing-stairs.py
    ├── 0074-search-a-2d-matrix.py
    ├── 0075-sort-colors.py
    ├── 0078-subsets.py
    ├── 0088-merge-sorted-array.py
    ├── 0094-binary-tree-inorder-traversal.py
    ├── 0098-validate-binary-search-tree.py
    ├── 0101-symmetric-tree.py
    ├── 0102-binary-tree-level-order-traversal.py
    ├── 0104-maximum-depth-of-binary-tree.py
    ├── 0108-convert-sorted-array-to-binary-search-tree.py
    ├── 0118-pascals-triangle.py
    ├── 0121-best-time-to-buy-and-sell-stock.py
    ├── 0136-single-number.py
    ├── 0139-word-break.py
    ├── 0141-linked-list-cycle.py
    ├── 0142-linked-list-cycle-ii.py
    ├── 0146-lru-cache.py
    ├── 0152-maximum-product-subarray.py
    ├── 0153-find-minimum-in-rotated-sorted-array.py
    ├── 0155-min-stack.py
    ├── 0169-majority-element.py
    ├── 0189-rotate-array.py
    ├── 0198-house-robber.py
    ├── 0200-number-of-islands.py
    ├── 0219-contains-duplicate-ii.py
    ├── 0226-invert-binary-tree.py
    ├── 0234-palindrome-linked-list.py
    ├── 0238-product-of-array-except-self.py
    ├── 0279-perfect-squares.py
    ├── 0287-find-the-duplicate-number.py
    ├── 0300-longest-increasing-subsequence.py
    ├── 0322-coin-change.py
    ├── 0349-intersection-of-two-arrays.py
    ├── 0394-decode-string.py
    ├── 0416-partition-equal-subset-sum.py
    ├── 0455-assign-cookies.py
    ├── 0509-fibonacci-number.py
    ├── 0543-diameter-of-binary-tree.py
    ├── 0560-subarray-sum-equals-k.py
    ├── 0622-design-circular-queue.py
    ├── 0686-repeated-string-match.py
    ├── 0739-daily-temperatures.py
    ├── 0763-partition-labels.py
    ├── 0912-sort-array.py
    └── 1122-relative-sort-array.py
```

## 文件命名规范

`solutions/题号-题目英文名.py`

- 题号补零到 4 位（例如第 1 题写 `0001`），这样按文件名排序就是按题号排序；
- 题目英文名全小写、单词之间用 `-` 连接，例如 `0001-two-sum.py`、`0002-add-two-numbers.py`。

图解等非代码文件放在 `notes/` 下，命名 `题号-说明.png`，在索引表的「思路」列里链接。

## 每做完一题，如何上传（三步）

1. 把新代码存成 `solutions/题号-题目英文名.py`。文件开头用几行注释写上「思路 + 复杂度」当题解（可参考已有文件），本地自测代码可加可不加。
2. 在本文件（README.md）的「题目索引」表格里**新增一行**，填上题号、题目、难度、语言、思路、代码文件链接和日期。
3. 打开 PowerShell，执行下面三条命令：

```powershell
cd D:\leetcode刷题记录
git add .
git commit -m "add 2, 16, 26. 三题"
git push
```

`git commit -m` 后面的说明按当前这道题填写即可。

> 提示：如果 `git push` 报 `Failed to connect to github.com port 443`，一般是本机直连 GitHub 被重置。打开 Clash 后执行 `git config --global http.https://github.com.proxy http://127.0.0.1:7890` 再 push；不需要代理时用 `git config --global --unset http.https://github.com.proxy` 恢复直连。GitHub 的登录凭证已保存在 Windows 凭据管理器（`git:https://github.com`）里，正常情况下不会再要求登录。

## 本地运行某一题

```powershell
cd D:\leetcode刷题记录
python solutions\0026-remove-duplicates-from-sorted-array.py
```

（题解文件只包含 `Solution` 类和注释，直接运行不会有输出；想自查可以在 LeetCode 网页上点「运行」，或临时补一段自测。）
