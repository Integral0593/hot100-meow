P = []


def add(id, slug, t, cat, d, desc, ref, tests, args=None, out="v", cmp="eq", prep=None, kind="func", show=None, cls=None):
    P.append(dict(id=id, slug=slug, t=t, cat=cat, d=d, desc=desc, ref=ref.strip("\n"), tests=tests,
                  args=args, out=out, cmp=cmp, prep=prep, kind=kind, show=show, cls=cls))


E, M, H = "简单", "中等", "困难"

# ---------------- 哈希 ----------------
add(1, "two-sum", "两数之和", "哈希", E,
    "给一个整数数组 nums 和目标值 target，找出数组里和为 target 的两个数，返回它们的下标。保证恰好有一个答案，同一个元素不能用两次，返回顺序不限。",
    """
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, x in enumerate(nums):
            if target - x in seen:
                return [seen[target - x], i]
            seen[x] = i
        return []
""", [[[2, 7, 11, 15], 9], [[3, 2, 4], 6], [[3, 3], 6], [[-1, -2, -3, -4, -5], -8], [[0, 4, 3, 0], 0]], cmp="sort")

add(49, "group-anagrams", "字母异位词分组", "哈希", M,
    "给一组字符串，把“字母异位词”（用的字母和个数完全相同、只是顺序不同的词）分到同一组，返回所有分组，组的顺序和组内顺序都不限。",
    """
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strs:
            groups["".join(sorted(s))].append(s)
        return list(groups.values())
""", [[["eat", "tea", "tan", "ate", "nat", "bat"]], [[""]], [["a"]], [["abc", "bca", "cab", "xyz", "zyx", "q"]]], cmp="sortin")

add(128, "longest-consecutive-sequence", "最长连续序列", "哈希", M,
    "给一个未排序的整数数组，找出数值连续（如 1,2,3,4）的最长序列的长度。这些数在原数组里不要求相邻。要求时间复杂度 O(n)。",
    """
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        best = 0
        for x in s:
            if x - 1 not in s:
                y = x
                while y + 1 in s:
                    y += 1
                best = max(best, y - x + 1)
        return best
""", [[[100, 4, 200, 1, 3, 2]], [[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]], [[]], [[1, 0, 1, 2]], [[9, 1, -3, 2, 4, 8, 3, -1, 6, -2, -4, 7]]])

# ---------------- 双指针 ----------------
add(283, "move-zeroes", "移动零", "双指针", E,
    "把数组里所有的 0 挪到末尾，非零元素保持原来的相对顺序。必须原地修改数组，不能复制一个新数组。",
    """
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        j = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                j += 1
""", [[[0, 1, 0, 3, 12]], [[0]], [[1, 2, 3]], [[0, 0, 1]]], out="arg0")

add(11, "container-with-most-water", "盛最多水的容器", "双指针", M,
    "数组 height 的第 i 个数是第 i 根竖线的高度。任选两根线，和 x 轴一起围成一个容器，能装的水 = 两线距离 × 较矮那根的高度。求最多能装多少水。",
    """
class Solution:
    def maxArea(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        best = 0
        while l < r:
            best = max(best, (r - l) * min(height[l], height[r]))
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return best
""", [[[1, 8, 6, 2, 5, 4, 8, 3, 7]], [[1, 1]], [[4, 3, 2, 1, 4]], [[1, 2, 1]]])

add(15, "3sum", "三数之和", "双指针", M,
    "找出数组里所有和为 0 的三元组（三个不同位置的数）。答案里不能有重复的三元组，顺序不限。",
    """
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n, res = len(nums), []
        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, n - 1
            while l < r:
                s = nums[i] + nums[l] + nums[r]
                if s < 0:
                    l += 1
                elif s > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    while l < r and nums[l] == nums[l + 1]:
                        l += 1
                    while l < r and nums[r] == nums[r - 1]:
                        r -= 1
                    l += 1
                    r -= 1
        return res
""", [[[-1, 0, 1, 2, -1, -4]], [[0, 1, 1]], [[0, 0, 0]], [[-2, 0, 1, 1, 2]], [[0, 0, 0, 0]]], cmp="sortin")

add(42, "trapping-rain-water", "接雨水", "双指针", H,
    "数组表示每个宽度为 1 的柱子高度，下雨后柱子之间的凹槽能存水。计算一共能接多少单位的雨水。",
    """
class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        lmax = rmax = 0
        ans = 0
        while l < r:
            lmax = max(lmax, height[l])
            rmax = max(rmax, height[r])
            if lmax < rmax:
                ans += lmax - height[l]
                l += 1
            else:
                ans += rmax - height[r]
                r -= 1
        return ans
""", [[[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]], [[4, 2, 0, 3, 2, 5]], [[]], [[2, 0, 2]], [[5, 4, 1, 2]]])

# ---------------- 滑动窗口 ----------------
add(3, "longest-substring-without-repeating-characters", "无重复字符的最长子串", "滑动窗口", M,
    "给一个字符串 s，找出其中不含重复字符的最长“子串”（必须连续）的长度。",
    """
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        left = 0
        best = 0
        for right, ch in enumerate(s):
            if ch in last and last[ch] >= left:
                left = last[ch] + 1
            last[ch] = right
            best = max(best, right - left + 1)
        return best
""", [["abcabcbb"], ["bbbbb"], ["pwwkew"], [""], [" "], ["dvdf"], ["abba"]])

add(438, "find-all-anagrams-in-a-string", "找到字符串中所有字母异位词", "滑动窗口", M,
    "给字符串 s 和 p，找出 s 中所有是 p 的字母异位词的子串，返回这些子串的起始下标，顺序不限。",
    """
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        n, m = len(s), len(p)
        if n < m:
            return []
        need = Counter(p)
        win = Counter(s[:m])
        res = [0] if win == need else []
        for i in range(m, n):
            win[s[i]] += 1
            win[s[i - m]] -= 1
            if win[s[i - m]] == 0:
                del win[s[i - m]]
            if win == need:
                res.append(i - m + 1)
        return res
""", [["cbaebabacd", "abc"], ["abab", "ab"], ["a", "ab"], ["aaaa", "aa"]], cmp="sort")

# ---------------- 子串 ----------------
add(560, "subarray-sum-equals-k", "和为 K 的子数组", "子串", M,
    "给整数数组 nums 和整数 k，统计和恰好为 k 的连续子数组有多少个。数组里可能有负数。",
    """
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cnt = defaultdict(int)
        cnt[0] = 1
        pre = ans = 0
        for x in nums:
            pre += x
            ans += cnt[pre - k]
            cnt[pre] += 1
        return ans
""", [[[1, 1, 1], 2], [[1, 2, 3], 3], [[1, -1, 0], 0], [[3, 4, 7, 2, -3, 1, 4, 2], 7], [[1], 0]])

add(239, "sliding-window-maximum", "滑动窗口最大值", "子串", H,
    "一个大小为 k 的窗口从数组最左边滑到最右边，每次右移一位。返回每个窗口位置里的最大值组成的数组。",
    """
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()
        res = []
        for i, x in enumerate(nums):
            while dq and nums[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if dq[0] <= i - k:
                dq.popleft()
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res
""", [[[1, 3, -1, -3, 5, 3, 6, 7], 3], [[1], 1], [[1, -1], 1], [[9, 11], 2], [[4, -2], 2], [[7, 2, 4], 2]])

add(76, "minimum-window-substring", "最小覆盖子串", "子串", H,
    "给字符串 s 和 t，找出 s 中包含 t 所有字符（重复的字符也要数够）的最短子串；找不到就返回空字符串。答案保证唯一。",
    """
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        left = 0
        start, best = 0, float("inf")
        for right, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            while missing == 0:
                if right - left + 1 < best:
                    start, best = left, right - left + 1
                need[s[left]] += 1
                if need[s[left]] > 0:
                    missing += 1
                left += 1
        return "" if best == float("inf") else s[start:start + best]
""", [["ADOBECODEBANC", "ABC"], ["a", "a"], ["a", "aa"], ["ab", "b"], ["aa", "aa"]])

# ---------------- 普通数组 ----------------
add(53, "maximum-subarray", "最大子数组和", "普通数组", M,
    "找出和最大的连续子数组（至少包含一个元素），返回这个最大和。",
    """
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur = best = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)
            best = max(best, cur)
        return best
""", [[[-2, 1, -3, 4, -1, 2, 1, -5, 4]], [[1]], [[5, 4, -1, 7, 8]], [[-3, -1, -2]]])

add(56, "merge-intervals", "合并区间", "普通数组", M,
    "给若干个区间 [start, end]，把所有有重叠（包括端点相接）的区间合并，返回合并后互不重叠的区间。",
    """
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        for s, e in intervals:
            if res and s <= res[-1][1]:
                res[-1][1] = max(res[-1][1], e)
            else:
                res.append([s, e])
        return res
""", [[[[1, 3], [2, 6], [8, 10], [15, 18]]], [[[1, 4], [4, 5]]], [[[1, 4], [0, 4]]], [[[1, 4], [2, 3]]], [[[1, 4], [0, 0]]]], cmp="sort")

add(189, "rotate-array", "轮转数组", "普通数组", M,
    "把数组向右轮转 k 步：每一步最后一个元素移到最前面。k 可能比数组长度大。要求原地修改。",
    """
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        k %= n

        def rev(i, j):
            while i < j:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1

        rev(0, n - 1)
        rev(0, k - 1)
        rev(k, n - 1)
""", [[[1, 2, 3, 4, 5, 6, 7], 3], [[-1, -100, 3, 99], 2], [[1, 2], 3], [[1], 0]], out="arg0")

add(238, "product-of-array-except-self", "除自身以外数组的乘积", "普通数组", M,
    "返回数组 answer，其中 answer[i] 等于 nums 中除了 nums[i] 以外所有数的乘积。不能用除法，要求 O(n) 时间。",
    """
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [1] * n
        for i in range(1, n):
            ans[i] = ans[i - 1] * nums[i - 1]
        r = 1
        for i in range(n - 1, -1, -1):
            ans[i] *= r
            r *= nums[i]
        return ans
""", [[[1, 2, 3, 4]], [[-1, 1, 0, -3, 3]], [[2, 3]], [[0, 0]]])

add(41, "first-missing-positive", "缺失的第一个正数", "普通数组", H,
    "给一个未排序的整数数组，找出没有出现的最小正整数。要求 O(n) 时间、只用常数级额外空间。",
    """
class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                j = nums[i] - 1
                nums[i], nums[j] = nums[j], nums[i]
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        return n + 1
""", [[[1, 2, 0]], [[3, 4, -1, 1]], [[7, 8, 9, 11, 12]], [[1]], [[1, 1]], [[2, 1]]])

# ---------------- 矩阵 ----------------
add(73, "set-matrix-zeroes", "矩阵置零", "矩阵", M,
    "如果矩阵里某个元素是 0，就把它所在的整行和整列都变成 0。要求原地修改。",
    """
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = set(), set()
        for i, row in enumerate(matrix):
            for j, v in enumerate(row):
                if v == 0:
                    rows.add(i)
                    cols.add(j)
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if i in rows or j in cols:
                    matrix[i][j] = 0
""", [[[[1, 1, 1], [1, 0, 1], [1, 1, 1]]], [[[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]], [[[1]]], [[[1, 0]]]], out="arg0")

add(54, "spiral-matrix", "螺旋矩阵", "矩阵", M,
    "按顺时针螺旋的顺序（从左上角开始，向右、向下、向左、向上一圈圈往里走），返回矩阵里的所有元素。",
    """
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
        while top <= bottom and left <= right:
            for j in range(left, right + 1):
                res.append(matrix[top][j])
            for i in range(top + 1, bottom + 1):
                res.append(matrix[i][right])
            if top < bottom and left < right:
                for j in range(right - 1, left - 1, -1):
                    res.append(matrix[bottom][j])
                for i in range(bottom - 1, top, -1):
                    res.append(matrix[i][left])
            top, bottom, left, right = top + 1, bottom - 1, left + 1, right - 1
        return res
""", [[[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]], [[[1]]], [[[1], [2], [3]]], [[[1, 2, 3]]]])

add(48, "rotate-image", "旋转图像", "矩阵", M,
    "把一个 n×n 的矩阵顺时针旋转 90 度，必须原地修改，不能另开一个矩阵。",
    """
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()
""", [[[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]], [[[1]]], [[[1, 2], [3, 4]]]], out="arg0")

add(240, "search-a-2d-matrix-ii", "搜索二维矩阵 II", "矩阵", M,
    "矩阵每一行从左到右升序，每一列从上到下升序。判断 target 是否在矩阵里，返回 True 或 False。",
    """
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i, j = 0, len(matrix[0]) - 1
        while i < len(matrix) and j >= 0:
            if matrix[i][j] == target:
                return True
            if matrix[i][j] > target:
                j -= 1
            else:
                i += 1
        return False
""", [[[[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]], 5],
      [[[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]], 20],
      [[[-5]], -5], [[[1, 4], [2, 5]], 3]])
