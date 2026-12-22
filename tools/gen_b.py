from gen_a import add, E, M, H

# ---------------- 链表 ----------------
add(160, "intersection-of-two-linked-lists", "相交链表", "链表", E,
    "给两个单链表的头结点 headA 和 headB，找出它们开始相交（从这里起共用同一批结点）的那个结点并返回；不相交就返回 None。测试里显示的 intersectVal/skipA/skipB 只是用来构造数据，你的函数只拿到两个头结点。",
    """
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        a, b = headA, headB
        while a is not b:
            a = a.next if a else headB
            b = b.next if b else headA
        return a
""", [[8, [4, 1, 8, 4, 5], [5, 6, 1, 8, 4, 5], 2, 3], [2, [1, 9, 1, 2, 4], [3, 2, 4], 3, 1], [0, [2, 6, 4], [1, 5], 3, 2], [1, [1], [1], 0, 0]],
    prep="inter", out="val", show=["intersectVal", "listA", "listB", "skipA", "skipB"])

add(206, "reverse-linked-list", "反转链表", "链表", E,
    "给单链表的头结点 head，把链表反转过来，返回反转后的头结点。",
    """
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        while head:
            nxt = head.next
            head.next = prev
            prev = head
            head = nxt
        return prev
""", [[[1, 2, 3, 4, 5]], [[1, 2]], [[]]], args=["L"], out="L")

add(234, "palindrome-linked-list", "回文链表", "链表", E,
    "判断一个单链表是不是回文（正着读和反着读一样）。进阶要求：O(n) 时间、O(1) 额外空间。",
    """
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = None
        while slow:
            nxt = slow.next
            slow.next = prev
            prev = slow
            slow = nxt
        a, b = head, prev
        while b:
            if a.val != b.val:
                return False
            a, b = a.next, b.next
        return True
""", [[[1, 2, 2, 1]], [[1, 2]], [[1]], [[1, 2, 1]], [[1, 2, 3, 1]]], args=["L"])

add(141, "linked-list-cycle", "环形链表", "链表", E,
    "判断链表里有没有环（顺着 next 走能回到走过的结点）。测试里的 pos 表示尾结点连回的位置，-1 表示没有环；你的函数只拿到 head。",
    """
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
""", [[[3, 2, 0, -4], 1], [[1, 2], 0], [[1], -1], [[], -1], [[1, 2, 3], 2]], prep="cyc", show=["head", "pos"])

add(142, "linked-list-cycle-ii", "环形链表 II", "链表", M,
    "如果链表有环，返回环开始的那个结点；没有环返回 None。测试里显示的是那个结点在链表中的下标（没有环为 -1）。不允许修改链表。",
    """
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                p = head
                while p is not slow:
                    p = p.next
                    slow = slow.next
                return p
        return None
""", [[[3, 2, 0, -4], 1], [[1, 2], 0], [[1], -1], [[], -1], [[1, 2, 3], 2]], prep="cyc", out="idx", show=["head", "pos"])

add(21, "merge-two-sorted-lists", "合并两个有序链表", "链表", E,
    "把两个升序链表合并成一个新的升序链表并返回。新链表由原来两个链表的结点拼接而成。",
    """
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = cur = ListNode()
        while list1 and list2:
            if list1.val <= list2.val:
                cur.next, list1 = list1, list1.next
            else:
                cur.next, list2 = list2, list2.next
            cur = cur.next
        cur.next = list1 or list2
        return dummy.next
""", [[[1, 2, 4], [1, 3, 4]], [[], []], [[], [0]], [[5], [1, 2, 4]]], args=["L", "L"], out="L")

add(2, "add-two-numbers", "两数相加", "链表", M,
    "两个非空链表各表示一个非负整数，数字按逆序存放（个位在链表头），每个结点存一位。把两个数相加，用同样的方式返回结果链表。",
    """
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = cur = ListNode()
        carry = 0
        while l1 or l2 or carry:
            s = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
            carry, d = divmod(s, 10)
            cur.next = ListNode(d)
            cur = cur.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next
""", [[[2, 4, 3], [5, 6, 4]], [[0], [0]], [[9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]], [[1], [9, 9]]], args=["L", "L"], out="L")

add(19, "remove-nth-node-from-end-of-list", "删除链表的倒数第 N 个结点", "链表", M,
    "删除链表的倒数第 n 个结点，返回链表的头结点。进阶：只遍历一遍。",
    """
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        fast = slow = dummy
        for _ in range(n):
            fast = fast.next
        while fast.next:
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next
        return dummy.next
""", [[[1, 2, 3, 4, 5], 2], [[1], 1], [[1, 2], 1], [[1, 2], 2]], args=["L", "v"], out="L")

add(24, "swap-nodes-in-pairs", "两两交换链表中的节点", "链表", M,
    "把链表中每相邻的两个结点交换位置，返回交换后的头结点。只能交换结点本身，不能只改结点里的值。",
    """
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = prev = ListNode(0, head)
        while prev.next and prev.next.next:
            a, b = prev.next, prev.next.next
            prev.next, a.next, b.next = b, b.next, a
            prev = a
        return dummy.next
""", [[[1, 2, 3, 4]], [[]], [[1]], [[1, 2, 3]]], args=["L"], out="L")

add(25, "reverse-nodes-in-k-group", "K 个一组翻转链表", "链表", H,
    "每 k 个结点为一组翻转链表，最后剩下不足 k 个的结点保持原样。只能改结点之间的指向，不能只改值。",
    """
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy
        while True:
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            group_next = kth.next
            prev, cur = group_next, group_prev.next
            while cur is not group_next:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            first = group_prev.next
            group_prev.next = kth
            group_prev = first
""", [[[1, 2, 3, 4, 5], 2], [[1, 2, 3, 4, 5], 3], [[1, 2, 3, 4, 5], 1], [[1, 2], 2]], args=["L", "v"], out="L")

add(138, "copy-list-with-random-pointer", "随机链表的复制", "链表", M,
    "链表的每个结点除了 next，还有一个 random 指针，可以指向任意结点或 None。请深拷贝整条链表：新建全部结点，新结点的 next 和 random 都要指向新链表里对应的结点。测试里每个结点写成 [值, random 指向的下标]。结点类叫 Node，属性是 val、next、random。",
    """
class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        if not head:
            return None
        mp = {}
        cur = head
        while cur:
            mp[cur] = Node(cur.val)
            cur = cur.next
        cur = head
        while cur:
            mp[cur].next = mp.get(cur.next)
            mp[cur].random = mp.get(cur.random)
            cur = cur.next
        return mp[head]
""", [[[[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]], [[[1, 1], [2, 1]]], [[[3, None], [3, 0], [3, None]]], [[]]], args=["R"], out="R")

add(148, "sort-list", "排序链表", "链表", M,
    "把链表按升序排序后返回。进阶：O(n log n) 时间、常数级空间。",
    """
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        mid = slow.next
        slow.next = None
        a, b = self.sortList(head), self.sortList(mid)
        dummy = cur = ListNode()
        while a and b:
            if a.val <= b.val:
                cur.next, a = a, a.next
            else:
                cur.next, b = b, b.next
            cur = cur.next
        cur.next = a or b
        return dummy.next
""", [[[4, 2, 1, 3]], [[-1, 5, 3, 4, 0]], [[]], [[1]], [[2, 2, 1]]], args=["L"], out="L")

add(23, "merge-k-sorted-lists", "合并 K 个升序链表", "链表", H,
    "给一个链表数组，每个链表都已升序排列。把它们合并成一个升序链表并返回。",
    """
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))
        dummy = cur = ListNode()
        while heap:
            _, i, node = heapq.heappop(heap)
            cur.next = node
            cur = node
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))
        return dummy.next
""", [[[[1, 4, 5], [1, 3, 4], [2, 6]]], [[]], [[[]]], [[[2], [], [-1]]]], args=["LL"], out="L")

add(146, "lru-cache", "LRU 缓存", "链表", M,
    "实现一个 LRUCache 类：LRUCache(capacity) 设定容量；get(key) 有就返回值，没有返回 -1；put(key, value) 写入或更新，容量满了就先删掉最久没被用过的那个。get 和 put 都要平均 O(1)。测试会依次调用“操作”里的方法，第一个是创建对象。",
    """
class DNode:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.mp = {}
        self.head, self.tail = DNode(), DNode()
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _add_front(self, node):
        node.prev, node.next = self.head, self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        if key not in self.mp:
            return -1
        node = self.mp[key]
        self._remove(node)
        self._add_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.mp:
            node = self.mp[key]
            node.val = value
            self._remove(node)
            self._add_front(node)
            return
        if len(self.mp) == self.cap:
            old = self.tail.prev
            self._remove(old)
            del self.mp[old.key]
        node = DNode(key, value)
        self.mp[key] = node
        self._add_front(node)
""", [{"ops": ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"], "args": [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]},
      {"ops": ["LRUCache", "put", "get", "put", "get", "get"], "args": [[1], [2, 1], [2], [3, 2], [2], [3]]},
      {"ops": ["LRUCache", "put", "put", "put", "get", "put", "get", "get", "get"], "args": [[2], [2, 1], [1, 1], [2, 3], [2], [4, 1], [1], [2], [4]]}],
    kind="design", cls="LRUCache")
