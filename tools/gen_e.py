from gen_a import add, E, M, H

# ---------------- 动态规划 ----------------
add(70, "climbing-stairs", "爬楼梯", "动态规划", E,
    "楼梯一共 n 阶，每次可以爬 1 阶或 2 阶。问有多少种不同的方法爬到楼顶。",
    """
class Solution:
    def climbStairs(self, n: int) -> int:
        a, b = 1, 1
        for _ in range(n - 1):
            a, b = b, a + b
        return b
""", [[2], [3], [1], [5], [45]])

add(118, "pascals-triangle", "杨辉三角", "动态规划", E,
    "生成杨辉三角的前 numRows 行：每行首尾是 1，中间每个数等于它左上方和右上方两个数之和。",
    """
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = [[1]]
        for _ in range(numRows - 1):
            prev = res[-1]
            res.append([1] + [prev[i] + prev[i + 1] for i in range(len(prev) - 1)] + [1])
        return res
""", [[5], [1], [2]])

add(198, "house-robber", "打家劫舍", "动态规划", M,
    "一排房子里各有一些钱（数组 nums）。相邻的两间房不能在同一晚都偷，否则会报警。求一晚最多能偷多少钱。",
    """
class Solution:
    def rob(self, nums: List[int]) -> int:
        prev, cur = 0, 0
        for x in nums:
            prev, cur = cur, max(cur, prev + x)
        return cur
""", [[[1, 2, 3, 1]], [[2, 7, 9, 3, 1]], [[0]], [[2, 1, 1, 2]]])

add(279, "perfect-squares", "完全平方数", "动态规划", M,
    "完全平方数是 1、4、9、16 这样的数。给整数 n，求最少用几个完全平方数相加能得到 n。",
    """
class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [float("inf")] * n
        for i in range(1, n + 1):
            j = 1
            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1
        return dp[n]
""", [[12], [13], [1], [4], [7]])

add(322, "coin-change", "零钱兑换", "动态规划", M,
    "给不同面额的硬币 coins（每种数量不限）和总金额 amount，求凑出这个金额最少要几枚硬币；凑不出就返回 -1。",
    """
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [0] + [float("inf")] * amount
        for i in range(1, amount + 1):
            for c in coins:
                if c <= i:
                    dp[i] = min(dp[i], dp[i - c] + 1)
        return dp[amount] if dp[amount] != float("inf") else -1
""", [[[1, 2, 5], 11], [[2], 3], [[1], 0], [[186, 419, 83, 408], 6249], [[2, 5, 10, 1], 27]])

add(139, "word-break", "单词拆分", "动态规划", M,
    "判断字符串 s 能不能被切成若干段，每一段都是字典 wordDict 里的单词。字典里的单词可以重复使用。",
    """
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        dp = [True] + [False] * len(s)
        for i in range(1, len(s) + 1):
            for j in range(i):
                if dp[j] and s[j:i] in words:
                    dp[i] = True
                    break
        return dp[-1]
""", [["leetcode", ["leet", "code"]], ["applepenapple", ["apple", "pen"]], ["catsandog", ["cats", "dog", "sand", "and", "cat"]], ["a", ["b"]], ["aaaaaaa", ["aaaa", "aaa"]]])

add(300, "longest-increasing-subsequence", "最长递增子序列", "动态规划", M,
    "求数组中最长的严格递增子序列的长度。子序列可以跳着选元素，但要保持原来的先后顺序。",
    """
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = []
        for x in nums:
            i = bisect_left(tails, x)
            if i == len(tails):
                tails.append(x)
            else:
                tails[i] = x
        return len(tails)
""", [[[10, 9, 2, 5, 3, 7, 101, 18]], [[0, 1, 0, 3, 2, 3]], [[7, 7, 7, 7]], [[1]], [[4, 10, 4, 3, 8, 9]]])

add(152, "maximum-product-subarray", "乘积最大子数组", "动态规划", M,
    "找出乘积最大的非空连续子数组，返回这个乘积。数组里可能有负数和 0。",
    """
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        hi = lo = best = nums[0]
        for x in nums[1:]:
            cands = (x, hi * x, lo * x)
            hi, lo = max(cands), min(cands)
            best = max(best, hi)
        return best
""", [[[2, 3, -2, 4]], [[-2, 0, -1]], [[-2]], [[-2, 3, -4]], [[0, 2]]])

add(416, "partition-equal-subset-sum", "分割等和子集", "动态规划", M,
    "给一个只含正整数的数组，判断能不能把它分成两个子集，使两个子集的元素和相等。",
    """
class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2
        dp = [True] + [False] * target
        for x in nums:
            for s in range(target, x - 1, -1):
                dp[s] = dp[s] or dp[s - x]
        return dp[target]
""", [[[1, 5, 11, 5]], [[1, 2, 3, 5]], [[1, 1]], [[2, 2, 3, 5]], [[1]]])

add(32, "longest-valid-parentheses", "最长有效括号", "动态规划", H,
    "字符串只包含 '(' 和 ')'，找出其中最长的、格式正确且连续的括号子串的长度。",
    """
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        st = [-1]
        best = 0
        for i, ch in enumerate(s):
            if ch == "(":
                st.append(i)
            else:
                st.pop()
                if not st:
                    st.append(i)
                else:
                    best = max(best, i - st[-1])
        return best
""", [["(()"], [")()())"], [""], ["()(()"], ["()(())"]])

# ---------------- 多维动态规划 ----------------
add(62, "unique-paths", "不同路径", "多维动态规划", M,
    "机器人在 m×n 网格的左上角，每次只能向右或向下走一步。走到右下角一共有多少条不同的路径。",
    """
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for _ in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]
        return dp[-1]
""", [[3, 7], [3, 2], [1, 1], [7, 3], [10, 10]])

add(64, "minimum-path-sum", "最小路径和", "多维动态规划", M,
    "网格里每格是一个非负整数。从左上角走到右下角，每次只能向右或向下，求路径上数字之和的最小值。",
    """
class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [float("inf")] * n
        dp[0] = 0
        for i in range(m):
            dp[0] += grid[i][0]
            for j in range(1, n):
                dp[j] = min(dp[j], dp[j - 1]) + grid[i][j]
        return dp[-1]
""", [[[[1, 3, 1], [1, 5, 1], [4, 2, 1]]], [[[1, 2, 3], [4, 5, 6]]], [[[5]]], [[[1], [2]]]])

add(5, "longest-palindromic-substring", "最长回文子串", "多维动态规划", M,
    "找出字符串 s 里最长的回文子串（必须连续）。有多个一样长的答案时，返回任意一个都可以。",
    """
class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = ""
        for c in range(len(s)):
            for l, r in ((c, c), (c, c + 1)):
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    l -= 1
                    r += 1
                if r - l - 1 > len(best):
                    best = s[l + 1:r]
        return best
""", [["babad"], ["cbbd"], ["a"], ["ac"], ["forgeeksskeegfor"]], cmp="palin")

add(1143, "longest-common-subsequence", "最长公共子序列", "多维动态规划", M,
    "求两个字符串最长公共子序列的长度。子序列可以跳着选字符，但要保持原来的先后顺序；没有公共子序列就返回 0。",
    """
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[m][n]
""", [["abcde", "ace"], ["abc", "abc"], ["abc", "def"], ["bsbininm", "jmjkbkjkv"]])

add(72, "edit-distance", "编辑距离", "多维动态规划", M,
    "把单词 word1 变成 word2，每次可以插入一个字符、删除一个字符或替换一个字符。求最少需要几次操作。",
    """
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
        return dp[m][n]
""", [["horse", "ros"], ["intention", "execution"], ["", ""], ["", "a"], ["abc", "abc"]])

# ---------------- 技巧 ----------------
add(136, "single-number", "只出现一次的数字", "技巧", E,
    "数组里除了某个数只出现一次以外，其余每个数都恰好出现两次。找出那个只出现一次的数。要求线性时间、常数额外空间。",
    """
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        x = 0
        for v in nums:
            x ^= v
        return x
""", [[[2, 2, 1]], [[4, 1, 2, 1, 2]], [[1]], [[-1, -1, -2]]])

add(169, "majority-element", "多数元素", "技巧", E,
    "多数元素是出现次数超过数组长度一半的元素，保证它一定存在。找出它。进阶：O(n) 时间、O(1) 空间。",
    """
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cand, cnt = None, 0
        for x in nums:
            if cnt == 0:
                cand = x
            cnt += 1 if x == cand else -1
        return cand
""", [[[3, 2, 3]], [[2, 2, 1, 1, 1, 2, 2]], [[1]], [[6, 5, 5]]])

add(75, "sort-colors", "颜色分类", "技巧", M,
    "数组里只有 0、1、2 三种数（代表红、白、蓝）。原地把它们排成所有 0 在前、1 在中间、2 在后。不能用库里的排序函数，最好只扫一遍。",
    """
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        lo, i, hi = 0, 0, len(nums) - 1
        while i <= hi:
            if nums[i] == 0:
                nums[lo], nums[i] = nums[i], nums[lo]
                lo += 1
                i += 1
            elif nums[i] == 2:
                nums[hi], nums[i] = nums[i], nums[hi]
                hi -= 1
            else:
                i += 1
""", [[[2, 0, 2, 1, 1, 0]], [[2, 0, 1]], [[0]], [[1, 1, 0]]], out="arg0")

add(31, "next-permutation", "下一个排列", "技巧", M,
    "把数组原地改成它的“下一个排列”：在所有排列按字典序从小到大排好后，紧挨着它的下一个。如果已经是最大的排列，就改成最小的（升序）。只能用常数额外空间。",
    """
class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1:] = reversed(nums[i + 1:])
""", [[[1, 2, 3]], [[3, 2, 1]], [[1, 1, 5]], [[1, 3, 2]], [[1]]], out="arg0")

add(287, "find-the-duplicate-number", "寻找重复数", "技巧", M,
    "数组有 n+1 个数，每个数都在 1 到 n 之间，其中只有一个数是重复的（可能重复多次）。不修改数组、只用常数额外空间，找出这个重复的数。",
    """
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        p = 0
        while p != slow:
            p = nums[p]
            slow = nums[slow]
        return p
""", [[[1, 3, 4, 2, 2]], [[3, 1, 3, 4, 2]], [[3, 3, 3, 3, 3]], [[1, 1]], [[2, 5, 9, 6, 9, 3, 8, 9, 7, 1]]])
