from gen_a import add, E, M, H

# ---------------- 二分查找 ----------------
add(35, "search-insert-position", "搜索插入位置", "二分查找", E,
    "在升序且无重复的数组里找 target：找到就返回下标，找不到就返回它应该插入的位置。要求 O(log n)。",
    """
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)
        while l < r:
            m = (l + r) // 2
            if nums[m] < target:
                l = m + 1
            else:
                r = m
        return l
""", [[[1, 3, 5, 6], 5], [[1, 3, 5, 6], 2], [[1, 3, 5, 6], 7], [[1, 3, 5, 6], 0], [[1], 1]])

add(74, "search-a-2d-matrix", "搜索二维矩阵", "二分查找", M,
    "矩阵每行升序，并且每行第一个数大于上一行最后一个数（相当于一个被折成多行的有序数组）。判断 target 是否在矩阵中。",
    """
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        l, r = 0, m * n - 1
        while l <= r:
            mid = (l + r) // 2
            v = matrix[mid // n][mid % n]
            if v == target:
                return True
            if v < target:
                l = mid + 1
            else:
                r = mid - 1
        return False
""", [[[[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3], [[[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13], [[[1]], 2], [[[1, 3]], 3]])

add(34, "find-first-and-last-position-of-element-in-sorted-array", "在排序数组中查找元素的第一个和最后一个位置", "二分查找", M,
    "在非递减数组里找 target 第一次和最后一次出现的下标，返回 [开始, 结束]；不存在返回 [-1, -1]。要求 O(log n)。",
    """
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def lower(t):
            l, r = 0, len(nums)
            while l < r:
                m = (l + r) // 2
                if nums[m] < t:
                    l = m + 1
                else:
                    r = m
            return l

        a = lower(target)
        if a == len(nums) or nums[a] != target:
            return [-1, -1]
        return [a, lower(target + 1) - 1]
""", [[[5, 7, 7, 8, 8, 10], 8], [[5, 7, 7, 8, 8, 10], 6], [[], 0], [[1], 1], [[2, 2], 2]])

add(33, "search-in-rotated-sorted-array", "搜索旋转排序数组", "二分查找", M,
    "一个升序且无重复的数组在某个位置被“转”了一下（如 [0,1,2,4,5,6,7] 变成 [4,5,6,7,0,1,2]）。在里面找 target 的下标，找不到返回 -1。要求 O(log n)。",
    """
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            if nums[l] <= nums[m]:
                if nums[l] <= target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            else:
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
        return -1
""", [[[4, 5, 6, 7, 0, 1, 2], 0], [[4, 5, 6, 7, 0, 1, 2], 3], [[1], 0], [[3, 1], 1], [[5, 1, 3], 5]])

add(153, "find-minimum-in-rotated-sorted-array", "寻找旋转排序数组中的最小值", "二分查找", M,
    "一个升序且无重复的数组被旋转过若干次（见上一题），找出其中的最小值。要求 O(log n)。",
    """
class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        return nums[l]
""", [[[3, 4, 5, 1, 2]], [[4, 5, 6, 7, 0, 1, 2]], [[11, 13, 15, 17]], [[2, 1]], [[1]]])

add(4, "median-of-two-sorted-arrays", "寻找两个正序数组的中位数", "二分查找", H,
    "给两个升序数组 nums1 和 nums2，求两个数组合并后的中位数（总数为偶数时取中间两个数的平均值）。要求 O(log(m+n))。",
    """
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a, b = nums1, nums2
        if len(a) > len(b):
            a, b = b, a
        m, n = len(a), len(b)
        half = (m + n + 1) // 2
        lo, hi = 0, m
        while lo <= hi:
            i = (lo + hi) // 2
            j = half - i
            al = a[i - 1] if i > 0 else float("-inf")
            ar = a[i] if i < m else float("inf")
            bl = b[j - 1] if j > 0 else float("-inf")
            br = b[j] if j < n else float("inf")
            if al <= br and bl <= ar:
                if (m + n) % 2:
                    return float(max(al, bl))
                return (max(al, bl) + min(ar, br)) / 2
            if al > br:
                hi = i - 1
            else:
                lo = i + 1
        return 0.0
""", [[[1, 3], [2]], [[1, 2], [3, 4]], [[], [1]], [[2], []], [[1, 3, 5], [2, 4, 6, 8]]], cmp="float")

# ---------------- 栈 ----------------
add(20, "valid-parentheses", "有效的括号", "栈", E,
    "字符串只包含 ()[]{}。判断括号是否有效：每个左括号都要被同类型的右括号按正确的顺序闭合。",
    """
class Solution:
    def isValid(self, s: str) -> bool:
        pair = {")": "(", "]": "[", "}": "{"}
        st = []
        for ch in s:
            if ch in pair:
                if not st or st.pop() != pair[ch]:
                    return False
            else:
                st.append(ch)
        return not st
""", [["()"], ["()[]{}"], ["(]"], ["([)]"], ["{[]}"], ["("], ["]"]])

add(155, "min-stack", "最小栈", "栈", M,
    "实现 MinStack 类：push(val) 入栈，pop() 弹出栈顶，top() 返回栈顶，getMin() 返回当前栈里的最小值。四个操作都要 O(1)。",
    """
class MinStack:
    def __init__(self):
        self.st = []

    def push(self, val: int) -> None:
        m = min(val, self.st[-1][1]) if self.st else val
        self.st.append((val, m))

    def pop(self) -> None:
        self.st.pop()

    def top(self) -> int:
        return self.st[-1][0]

    def getMin(self) -> int:
        return self.st[-1][1]
""", [{"ops": ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"], "args": [[], [-2], [0], [-3], [], [], [], []]},
      {"ops": ["MinStack", "push", "push", "push", "getMin", "pop", "getMin"], "args": [[], [0], [1], [0], [], [], []]}],
    kind="design", cls="MinStack")

add(394, "decode-string", "字符串解码", "栈", M,
    "编码规则是 k[字符串]，表示方括号里的内容重复 k 次，可以嵌套。把编码后的字符串还原，例如 3[a2[c]] 变成 accaccacc。",
    """
class Solution:
    def decodeString(self, s: str) -> str:
        st = []
        cur, num = "", 0
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == "[":
                st.append((cur, num))
                cur, num = "", 0
            elif ch == "]":
                prev, k = st.pop()
                cur = prev + cur * k
            else:
                cur += ch
        return cur
""", [["3[a]2[bc]"], ["3[a2[c]]"], ["2[abc]3[cd]ef"], ["abc"], ["10[a]"]])

add(739, "daily-temperatures", "每日温度", "栈", M,
    "temperatures[i] 是第 i 天的气温。对每一天，求还要等几天才会出现更高的气温；之后都不会更高就填 0。",
    """
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)
        st = []
        for i, t in enumerate(temperatures):
            while st and temperatures[st[-1]] < t:
                j = st.pop()
                ans[j] = i - j
            st.append(i)
        return ans
""", [[[73, 74, 75, 71, 69, 72, 76, 73]], [[30, 40, 50, 60]], [[30, 60, 90]], [[90, 80, 70]], [[55]]])

add(84, "largest-rectangle-in-histogram", "柱状图中最大的矩形", "栈", H,
    "数组表示柱状图里每根宽度为 1 的柱子的高度，柱子彼此相邻。求能在图中勾勒出的矩形的最大面积。",
    """
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        st = [-1]
        best = 0
        hs = heights + [0]
        for i, h in enumerate(hs):
            while st[-1] != -1 and hs[st[-1]] >= h:
                height = hs[st.pop()]
                best = max(best, height * (i - st[-1] - 1))
            st.append(i)
        return best
""", [[[2, 1, 5, 6, 2, 3]], [[2, 4]], [[1]], [[2, 1, 2]], [[6, 2, 5, 4, 5, 1, 6]]])

# ---------------- 堆 ----------------
add(215, "kth-largest-element-in-an-array", "数组中的第K个最大元素", "堆", M,
    "返回数组排序后第 k 大的元素（注意是排序后的第 k 大，不是第 k 个不同的数）。希望不用完整排序就做出来。",
    """
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        for x in nums:
            heapq.heappush(heap, x)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]
""", [[[3, 2, 1, 5, 6, 4], 2], [[3, 2, 3, 1, 2, 4, 5, 5, 6], 4], [[1], 1], [[-1, -1], 2]])

add(347, "top-k-frequent-elements", "前 K 个高频元素", "堆", M,
    "返回数组中出现次数最多的 k 个元素，顺序不限。保证答案唯一。时间复杂度要优于 O(n log n)。",
    """
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = Counter(nums)
        return [x for x, _ in heapq.nlargest(k, cnt.items(), key=lambda p: p[1])]
""", [[[1, 1, 1, 2, 2, 3], 2], [[1], 1], [[4, 1, -1, 2, -1, 2, 3], 2]], cmp="sort")

add(295, "find-median-from-data-stream", "数据流的中位数", "堆", H,
    "实现 MedianFinder 类：addNum(num) 加入一个数；findMedian() 返回目前所有数的中位数（偶数个时取中间两个的平均值）。",
    """
class MedianFinder:
    def __init__(self):
        self.lo = []
        self.hi = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def findMedian(self) -> float:
        if len(self.lo) > len(self.hi):
            return float(-self.lo[0])
        return (-self.lo[0] + self.hi[0]) / 2
""", [{"ops": ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"], "args": [[], [1], [2], [], [3], []]},
      {"ops": ["MedianFinder", "addNum", "findMedian", "addNum", "findMedian", "addNum", "findMedian", "addNum", "findMedian", "addNum", "findMedian"],
       "args": [[], [-1], [], [-2], [], [-3], [], [-4], [], [-5], []]}],
    kind="design", cls="MedianFinder", cmp="float")

# ---------------- 贪心 ----------------
add(121, "best-time-to-buy-and-sell-stock", "买卖股票的最佳时机", "贪心", E,
    "prices[i] 是第 i 天的股价。只能选一天买入、之后的某一天卖出，求最大利润；赚不到钱就返回 0。",
    """
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low, best = float("inf"), 0
        for p in prices:
            low = min(low, p)
            best = max(best, p - low)
        return best
""", [[[7, 1, 5, 3, 6, 4]], [[7, 6, 4, 3, 1]], [[1]], [[2, 4, 1]], [[3, 2, 6, 5, 0, 3]]])

add(55, "jump-game", "跳跃游戏", "贪心", M,
    "你站在数组第一个位置，nums[i] 表示从位置 i 最多能往前跳几步。判断能不能到达最后一个位置。",
    """
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        far = 0
        for i, x in enumerate(nums):
            if i > far:
                return False
            far = max(far, i + x)
        return True
""", [[[2, 3, 1, 1, 4]], [[3, 2, 1, 0, 4]], [[0]], [[2, 0, 0]], [[1, 0, 1, 0]]])

add(45, "jump-game-ii", "跳跃游戏 II", "贪心", M,
    "规则同上一题，并且保证一定能到达最后一个位置。求最少跳几次。",
    """
class Solution:
    def jump(self, nums: List[int]) -> int:
        steps = end = far = 0
        for i in range(len(nums) - 1):
            far = max(far, i + nums[i])
            if i == end:
                steps += 1
                end = far
        return steps
""", [[[2, 3, 1, 1, 4]], [[2, 3, 0, 1, 4]], [[0]], [[1, 2]], [[1, 1, 1, 1]]])

add(763, "partition-labels", "划分字母区间", "贪心", M,
    "把字符串切成尽可能多的片段，要求同一个字母只出现在一个片段里。按顺序返回每个片段的长度。",
    """
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last = {ch: i for i, ch in enumerate(s)}
        res = []
        start = end = 0
        for i, ch in enumerate(s):
            end = max(end, last[ch])
            if i == end:
                res.append(end - start + 1)
                start = i + 1
        return res
""", [["ababcbacadefegdehijhklij"], ["eccbbbbdec"], ["a"], ["abc"]])
