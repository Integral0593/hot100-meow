from gen_a import add, E, M, H

N = None
BIG = [3, 5, 1, 6, 2, 0, 8, N, N, 7, 4]

# ---------------- 二叉树 ----------------
add(94, "binary-tree-inorder-traversal", "二叉树的中序遍历", "二叉树", E,
    "返回二叉树的中序遍历结果（左子树 → 根 → 右子树）。测试里的树按层序写，None 表示空位置。",
    """
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res, st, cur = [], [], root
        while cur or st:
            while cur:
                st.append(cur)
                cur = cur.left
            cur = st.pop()
            res.append(cur.val)
            cur = cur.right
        return res
""", [[[1, N, 2, 3]], [[]], [[1]], [[1, 2, 3, 4, 5, N, 8, N, N, 6, 7, 9]]], args=["T"])

add(104, "maximum-depth-of-binary-tree", "二叉树的最大深度", "二叉树", E,
    "求二叉树的最大深度：从根结点到最远叶子结点的路径上一共有几个结点。",
    """
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
""", [[[3, 9, 20, N, N, 15, 7]], [[1, N, 2]], [[]], [[1, 2, 3, 4, N, N, 5, 6]]], args=["T"])

add(226, "invert-binary-tree", "翻转二叉树", "二叉树", E,
    "把二叉树左右镜像翻转（每个结点的左右孩子互换），返回根结点。",
    """
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root:
            root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
""", [[[4, 2, 7, 1, 3, 6, 9]], [[2, 1, 3]], [[]], [[1, 2]]], args=["T"], out="T")

add(101, "symmetric-tree", "对称二叉树", "二叉树", E,
    "判断一棵二叉树是不是轴对称的（以根为中线，左右两边互为镜像）。",
    """
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def mirror(a, b):
            if not a or not b:
                return a is b
            return a.val == b.val and mirror(a.left, b.right) and mirror(a.right, b.left)
        return mirror(root.left, root.right)
""", [[[1, 2, 2, 3, 4, 4, 3]], [[1, 2, 2, N, 3, N, 3]], [[1]], [[1, 2, 2, 2, N, 2]]], args=["T"])

add(543, "diameter-of-binary-tree", "二叉树的直径", "二叉树", E,
    "二叉树的直径是任意两个结点之间最长路径上的边数，这条路径不一定经过根。求直径。",
    """
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0

        def depth(n):
            nonlocal best
            if not n:
                return 0
            l, r = depth(n.left), depth(n.right)
            best = max(best, l + r)
            return 1 + max(l, r)

        depth(root)
        return best
""", [[[1, 2, 3, 4, 5]], [[1, 2]], [[1]], [[4, -7, -3, N, N, -9, -3, 9, -7, -4, N, 6, N, -6, -6, N, N, 0, 6, 5, N, 9, N, N, -1, -4, N, N, N, -2]]], args=["T"])

add(102, "binary-tree-level-order-traversal", "二叉树的层序遍历", "二叉树", M,
    "按层从上到下、每层从左到右遍历二叉树，每一层的值放在一个列表里，返回所有层。",
    """
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res, q = [], deque([root])
        while q:
            level = []
            for _ in range(len(q)):
                n = q.popleft()
                level.append(n.val)
                if n.left:
                    q.append(n.left)
                if n.right:
                    q.append(n.right)
            res.append(level)
        return res
""", [[[3, 9, 20, N, N, 15, 7]], [[1]], [[]], [[1, 2, 3, 4, N, N, 5]]], args=["T"])

add(108, "convert-sorted-array-to-binary-search-tree", "将有序数组转换为二叉搜索树", "二叉树", E,
    "把一个升序数组变成一棵“平衡”的二叉搜索树（每个结点左右子树高度差不超过 1）。答案不唯一，满足条件即可。",
    """
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def build(l, r):
            if l > r:
                return None
            m = (l + r) // 2
            return TreeNode(nums[m], build(l, m - 1), build(m + 1, r))
        return build(0, len(nums) - 1)
""", [[[-10, -3, 0, 5, 9]], [[1, 3]], [[0]], [[1, 2, 3, 4, 5, 6, 7]]], out="T", cmp="balbst")

add(98, "validate-binary-search-tree", "验证二叉搜索树", "二叉树", M,
    "判断一棵二叉树是不是有效的二叉搜索树：每个结点左子树所有值都严格小于它，右子树所有值都严格大于它，而且左右子树本身也是二叉搜索树。",
    """
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def ok(n, lo, hi):
            if not n:
                return True
            if not (lo < n.val < hi):
                return False
            return ok(n.left, lo, n.val) and ok(n.right, n.val, hi)
        return ok(root, float("-inf"), float("inf"))
""", [[[2, 1, 3]], [[5, 1, 4, N, N, 3, 6]], [[2, 2, 2]], [[5, 4, 6, N, N, 3, 7]], [[2147483647]]], args=["T"])

add(230, "kth-smallest-element-in-a-bst", "二叉搜索树中第 K 小的元素", "二叉树", M,
    "给二叉搜索树的根结点和整数 k，找出树中第 k 小的值（k 从 1 开始数）。",
    """
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        st, cur = [], root
        while True:
            while cur:
                st.append(cur)
                cur = cur.left
            cur = st.pop()
            k -= 1
            if k == 0:
                return cur.val
            cur = cur.right
""", [[[3, 1, 4, N, 2], 1], [[5, 3, 6, 2, 4, N, N, 1], 3], [[1], 1], [[2, 1, 3], 3]], args=["T", "v"])

add(199, "binary-tree-right-side-view", "二叉树的右视图", "二叉树", M,
    "想象你站在二叉树的右边，从上往下看，按顺序返回你能看到的结点值（每层最右边那个）。",
    """
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []

        def dfs(n, d):
            if not n:
                return
            if d == len(res):
                res.append(n.val)
            dfs(n.right, d + 1)
            dfs(n.left, d + 1)

        dfs(root, 0)
        return res
""", [[[1, 2, 3, N, 5, N, 4]], [[1, N, 3]], [[]], [[1, 2, 3, 4]]], args=["T"])

add(114, "flatten-binary-tree-to-linked-list", "二叉树展开为链表", "二叉树", M,
    "把二叉树原地展开成一条“链表”：仍用 TreeNode，right 指向下一个结点，left 全部为 None，顺序和先序遍历（根 → 左 → 右）一致。函数不返回值，测试检查展开后的树。",
    """
class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        cur = root
        while cur:
            if cur.left:
                p = cur.left
                while p.right:
                    p = p.right
                p.right = cur.right
                cur.right = cur.left
                cur.left = None
            cur = cur.right
""", [[[1, 2, 5, 3, 4, N, 6]], [[]], [[0]], [[1, 2, N, 3]]], args=["T"], out="arg0")

add(105, "construct-binary-tree-from-preorder-and-inorder-traversal", "从前序与中序遍历序列构造二叉树", "二叉树", M,
    "给一棵树的先序遍历 preorder 和中序遍历 inorder（值互不相同），把原来的二叉树还原出来，返回根结点。",
    """
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pos = {v: i for i, v in enumerate(inorder)}
        it = iter(preorder)

        def build(l, r):
            if l > r:
                return None
            v = next(it)
            m = pos[v]
            node = TreeNode(v)
            node.left = build(l, m - 1)
            node.right = build(m + 1, r)
            return node

        return build(0, len(inorder) - 1)
""", [[[3, 9, 20, 15, 7], [9, 3, 15, 20, 7]], [[-1], [-1]], [[1, 2, 3], [3, 2, 1]], [[1, 2, 4, 5, 3], [4, 2, 5, 1, 3]]], out="T")

add(437, "path-sum-iii", "路径总和 III", "二叉树", M,
    "统计二叉树里有多少条路径的结点值之和等于 targetSum。路径必须一直往下走（从父到子），但不要求从根开始、也不要求在叶子结束。",
    """
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        cnt = defaultdict(int)
        cnt[0] = 1

        def dfs(n, pre):
            if not n:
                return 0
            pre += n.val
            res = cnt[pre - targetSum]
            cnt[pre] += 1
            res += dfs(n.left, pre) + dfs(n.right, pre)
            cnt[pre] -= 1
            return res

        return dfs(root, 0)
""", [[[10, 5, -3, 3, 2, N, 11, 3, -2, N, 1], 8], [[5, 4, 8, 11, N, 13, 4, 7, 2, N, N, 5, 1], 22], [[], 0], [[1], 1], [[1, -1, 1], 0]], args=["T", "v"])

add(236, "lowest-common-ancestor-of-a-binary-tree", "二叉树的最近公共祖先", "二叉树", M,
    "给二叉树和其中两个结点 p、q，找出它们的最近公共祖先：同时是 p 和 q 的祖先、且离它们最近（最深）的结点。一个结点也算它自己的祖先。测试里 p、q 显示为结点的值，输出显示为祖先结点的值。",
    """
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root or root is p or root is q:
            return root
        l = self.lowestCommonAncestor(root.left, p, q)
        r = self.lowestCommonAncestor(root.right, p, q)
        if l and r:
            return root
        return l or r
""", [[BIG, 5, 1], [BIG, 5, 4], [[1, 2], 1, 2], [BIG, 7, 8]], prep="lca", out="val", show=["root", "p", "q"])

add(124, "binary-tree-maximum-path-sum", "二叉树中的最大路径和", "二叉树", H,
    "路径是沿着父子连接走的一串结点，每个结点最多出现一次，不一定经过根，至少有一个结点。求所有路径中结点值之和的最大值。",
    """
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float("-inf")

        def gain(n):
            nonlocal best
            if not n:
                return 0
            l = max(gain(n.left), 0)
            r = max(gain(n.right), 0)
            best = max(best, n.val + l + r)
            return n.val + max(l, r)

        gain(root)
        return best
""", [[[1, 2, 3]], [[-10, 9, 20, N, N, 15, 7]], [[-3]], [[2, -1]], [[1, -2, 3]]], args=["T"])

# ---------------- 图论 ----------------
add(200, "number-of-islands", "岛屿数量", "图论", M,
    "网格里 '1' 是陆地、'0' 是水（注意是字符串）。上下左右相连的陆地组成一座岛，求岛屿的数量。网格外面都当作水。",
    """
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        def sink(i, j):
            if 0 <= i < m and 0 <= j < n and grid[i][j] == "1":
                grid[i][j] = "0"
                sink(i + 1, j)
                sink(i - 1, j)
                sink(i, j + 1)
                sink(i, j - 1)

        cnt = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    cnt += 1
                    sink(i, j)
        return cnt
""", [[[["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]]],
      [[["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]],
      [[["0"]]], [[["1", "0", "1"], ["0", "1", "0"], ["1", "0", "1"]]]])

add(994, "rotting-oranges", "腐烂的橘子", "图论", M,
    "网格里 0 是空格，1 是新鲜橘子，2 是烂橘子。每过一分钟，烂橘子会让上下左右相邻的新鲜橘子也烂掉。求所有橘子都烂掉最少要几分钟；永远做不到就返回 -1。",
    """
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        q = deque()
        fresh = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1
        minutes = 0
        while q and fresh:
            minutes += 1
            for _ in range(len(q)):
                i, j = q.popleft()
                for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                    if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                        grid[x][y] = 2
                        fresh -= 1
                        q.append((x, y))
        return -1 if fresh else minutes
""", [[[[2, 1, 1], [1, 1, 0], [0, 1, 1]]], [[[2, 1, 1], [0, 1, 1], [1, 0, 1]]], [[[0, 2]]], [[[0]]], [[[1]]]])

add(207, "course-schedule", "课程表", "图论", M,
    "一共 numCourses 门课，编号 0 到 numCourses-1。prerequisites[i] = [a, b] 表示学 a 之前必须先学完 b。判断能不能学完所有课程。",
    """
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        g = defaultdict(list)
        indeg = [0] * numCourses
        for a, b in prerequisites:
            g[b].append(a)
            indeg[a] += 1
        q = deque(i for i in range(numCourses) if indeg[i] == 0)
        done = 0
        while q:
            u = q.popleft()
            done += 1
            for v in g[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        return done == numCourses
""", [[2, [[1, 0]]], [2, [[1, 0], [0, 1]]], [3, []], [4, [[1, 0], [2, 1], [3, 2], [1, 3]]], [5, [[1, 4], [2, 4], [3, 1], [3, 2]]]])

add(208, "implement-trie-prefix-tree", "实现 Trie（前缀树）", "图论", M,
    "实现 Trie 类：insert(word) 插入单词；search(word) 判断这个完整单词是否插入过；startsWith(prefix) 判断有没有已插入的单词以 prefix 开头。",
    """
class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        cur = self.root
        for ch in word:
            cur = cur.setdefault(ch, {})
        cur["#"] = True

    def _walk(self, s):
        cur = self.root
        for ch in s:
            if ch not in cur:
                return None
            cur = cur[ch]
        return cur

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and "#" in node

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None
""", [{"ops": ["Trie", "insert", "search", "search", "startsWith", "insert", "search"], "args": [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]},
      {"ops": ["Trie", "insert", "insert", "search", "startsWith", "startsWith", "search"], "args": [[], ["ab"], ["abc"], ["a"], ["abd"], ["abc"], ["abc"]]}],
    kind="design", cls="Trie")

# ---------------- 回溯 ----------------
add(46, "permutations", "全排列", "回溯", M,
    "给一个不含重复数字的数组，返回它所有可能的排列，顺序不限。",
    """
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, path, used = [], [], [False] * len(nums)

        def bt():
            if len(path) == len(nums):
                res.append(path[:])
                return
            for i, x in enumerate(nums):
                if not used[i]:
                    used[i] = True
                    path.append(x)
                    bt()
                    path.pop()
                    used[i] = False

        bt()
        return res
""", [[[1, 2, 3]], [[0, 1]], [[1]]], cmp="sortout")

add(78, "subsets", "子集", "回溯", M,
    "给一个元素互不相同的数组，返回它所有的子集（包括空集），不能有重复子集，顺序不限。",
    """
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res, path = [], []

        def bt(start):
            res.append(path[:])
            for i in range(start, len(nums)):
                path.append(nums[i])
                bt(i + 1)
                path.pop()

        bt(0)
        return res
""", [[[1, 2, 3]], [[0]], [[1, 2]]], cmp="sortin")

add(17, "letter-combinations-of-a-phone-number", "电话号码的字母组合", "回溯", M,
    "手机九宫格上 2 对应 abc，3 对应 def，……，7 对应 pqrs，9 对应 wxyz。给一串由 2-9 组成的数字，返回它能表示的所有字母组合，顺序不限；输入为空时返回空列表。",
    """
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        mp = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
        res = []

        def bt(i, cur):
            if i == len(digits):
                res.append(cur)
                return
            for ch in mp[digits[i]]:
                bt(i + 1, cur + ch)

        bt(0, "")
        return res
""", [["23"], [""], ["2"], ["79"]], cmp="sortout")

add(39, "combination-sum", "组合总和", "回溯", M,
    "给一个无重复元素的正整数数组 candidates 和目标 target，找出所有和为 target 的组合。同一个数可以被选无限次；只是顺序不同的组合算同一个。顺序不限。",
    """
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res, path = [], []

        def bt(start, remain):
            if remain == 0:
                res.append(path[:])
                return
            for i in range(start, len(candidates)):
                c = candidates[i]
                if c > remain:
                    break
                path.append(c)
                bt(i, remain - c)
                path.pop()

        bt(0, target)
        return res
""", [[[2, 3, 6, 7], 7], [[2, 3, 5], 8], [[2], 1], [[8, 7, 4, 3], 11]], cmp="sortin")

add(22, "generate-parentheses", "括号生成", "回溯", M,
    "给数字 n，生成所有由 n 对括号组成的有效括号组合（每个右括号都有对应的左括号），顺序不限。",
    """
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def bt(cur, open_, close):
            if len(cur) == 2 * n:
                res.append(cur)
                return
            if open_ < n:
                bt(cur + "(", open_ + 1, close)
            if close < open_:
                bt(cur + ")", open_, close + 1)

        bt("", 0, 0)
        return res
""", [[3], [1], [2], [4]], cmp="sortout")

add(79, "word-search", "单词搜索", "回溯", M,
    "在字符网格里找单词 word：从任意格子出发，每次走到上下左右相邻的格子，依次拼出 word，同一个格子不能重复使用。找得到返回 True。",
    """
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])

        def dfs(i, j, k):
            if k == len(word):
                return True
            if not (0 <= i < m and 0 <= j < n) or board[i][j] != word[k]:
                return False
            ch, board[i][j] = board[i][j], "#"
            found = dfs(i + 1, j, k + 1) or dfs(i - 1, j, k + 1) or dfs(i, j + 1, k + 1) or dfs(i, j - 1, k + 1)
            board[i][j] = ch
            return found

        return any(dfs(i, j, 0) for i in range(m) for j in range(n))
""", [[[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED"],
      [[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "SEE"],
      [[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCB"],
      [[["a"]], "a"], [[["a", "b"], ["c", "d"]], "abdc"]])

add(131, "palindrome-partitioning", "分割回文串", "回溯", M,
    "把字符串 s 切成若干段，要求每一段都是回文串。返回所有可能的切法，顺序不限。",
    """
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, path = [], []

        def bt(start):
            if start == len(s):
                res.append(path[:])
                return
            for end in range(start + 1, len(s) + 1):
                piece = s[start:end]
                if piece == piece[::-1]:
                    path.append(piece)
                    bt(end)
                    path.pop()

        bt(0)
        return res
""", [["aab"], ["a"], ["efe"], ["abba"]], cmp="sortout")

add(51, "n-queens", "N 皇后", "回溯", H,
    "在 n×n 棋盘上放 n 个皇后，使它们互相攻击不到（任意两个不同行、不同列、不在同一条斜线上）。返回所有摆法，每种摆法是 n 个字符串，'Q' 是皇后、'.' 是空位。顺序不限。",
    """
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res, cols = [], []
        used_c, d1, d2 = set(), set(), set()

        def bt(r):
            if r == n:
                res.append(["." * c + "Q" + "." * (n - c - 1) for c in cols])
                return
            for c in range(n):
                if c in used_c or r - c in d1 or r + c in d2:
                    continue
                used_c.add(c); d1.add(r - c); d2.add(r + c); cols.append(c)
                bt(r + 1)
                used_c.remove(c); d1.remove(r - c); d2.remove(r + c); cols.pop()

        bt(0)
        return res
""", [[4], [1], [2], [3], [5]], cmp="sortout")
