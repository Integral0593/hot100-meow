import json, sys, io, copy, traceback, math, time as _time
from typing import *
import collections, heapq, bisect, itertools, functools, string, re, random
from collections import defaultdict, Counter, deque, OrderedDict
from heapq import heappush, heappop, heapify, heappushpop, nlargest, nsmallest
from functools import lru_cache, reduce
from itertools import accumulate, permutations, combinations, product
from bisect import bisect_left, bisect_right, insort
from math import inf
try:
    from functools import cache
except ImportError:
    pass


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return "ListNode(%r)" % (self.val,)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return "TreeNode(%r)" % (self.val,)


class Node:
    def __init__(self, x=0, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random

    def __repr__(self):
        return "Node(%r)" % (self.val,)


_SRC = []


class _Bad(Exception):
    pass


class _TLE(Exception):
    pass


def _tracer(deadline, files=("solution.py",)):
    cnt = [0]

    def local(frame, event, arg):
        cnt[0] += 1
        if (cnt[0] & 255) == 0 and _time.time() > deadline:
            raise _TLE()
        return local

    def glob(frame, event, arg):
        if frame.f_code.co_filename in files:
            return local
        return None

    return glob


def _mk_list_nodes(a):
    nodes = [ListNode(v) for v in a]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    return nodes


def _mk_list(a):
    n = _mk_list_nodes(a)
    return n[0] if n else None


def _list_out(h):
    out, seen = [], set()
    while h is not None:
        if id(h) in seen:
            raise _Bad("返回的链表里有环，检查一下是不是有指针没断开")
        seen.add(id(h))
        if not hasattr(h, "val"):
            raise _Bad("返回值应该是链表结点 ListNode 或 None")
        out.append(h.val)
        h = h.next
    return out


def _mk_tree(a):
    if not a or a[0] is None:
        return None
    it = iter(a)
    root = TreeNode(next(it))
    q = deque([root])
    while q:
        n = q.popleft()
        try:
            v = next(it)
        except StopIteration:
            break
        if v is not None:
            n.left = TreeNode(v)
            q.append(n.left)
        try:
            v = next(it)
        except StopIteration:
            break
        if v is not None:
            n.right = TreeNode(v)
            q.append(n.right)
    return root


def _tree_out(r):
    if r is None:
        return []
    out, q, seen = [], deque([r]), set()
    while q:
        n = q.popleft()
        if n is None:
            out.append(None)
            continue
        if id(n) in seen:
            raise _Bad("返回的树里有结点被重复指向（可能出现了环）")
        seen.add(id(n))
        out.append(n.val)
        q.append(n.left)
        q.append(n.right)
    while out and out[-1] is None:
        out.pop()
    return out


def _mk_random(a):
    nodes = [Node(v) for v, _ in a]
    for i, (v, r) in enumerate(a):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        nodes[i].random = nodes[r] if r is not None else None
    return (nodes[0] if nodes else None), nodes


def _random_out(h, orig):
    ids = set(id(x) for x in orig)
    nodes, idx, c = [], {}, h
    while c is not None:
        if id(c) in idx:
            raise _Bad("返回的链表里有环")
        if id(c) in ids:
            raise _Bad("返回的链表用到了原链表的结点，这不是深拷贝")
        idx[id(c)] = len(nodes)
        nodes.append(c)
        c = c.next
    out = []
    for n in nodes:
        r = n.random
        if r is None:
            out.append([n.val, None])
        elif id(r) in ids:
            raise _Bad("新结点的 random 指向了原链表的结点，这不是深拷贝")
        elif id(r) not in idx:
            raise _Bad("新结点的 random 指向了不在新链表里的结点")
        else:
            out.append([n.val, idx[id(r)]])
    return out


def _find(root, v):
    st = [root]
    while st:
        n = st.pop()
        if n is None:
            continue
        if n.val == v:
            return n
        st.append(n.left)
        st.append(n.right)
    return None


def _norm(x):
    if isinstance(x, tuple):
        x = list(x)
    if isinstance(x, list):
        return [_norm(v) for v in x]
    if isinstance(x, (ListNode, TreeNode, Node)):
        raise _Bad("这里应该返回普通值，但你返回了一个结点对象")
    if isinstance(x, float) and x.is_integer() and abs(x) < 1e15:
        return x
    return x


def _key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False)


def _sort_list(x):
    if not isinstance(x, list):
        return x
    return sorted(x, key=_key)


def _cmp(mode, got, exp, raw):
    if mode == "eq":
        if isinstance(exp, bool) != isinstance(got, bool):
            return False
        return got == exp
    if mode == "sort":
        return isinstance(got, list) and _sort_list(got) == _sort_list(exp)
    if mode == "sortout":
        return isinstance(got, list) and _sort_list(got) == _sort_list(exp)
    if mode == "sortin":
        if not isinstance(got, list) or not all(isinstance(g, list) for g in got):
            return False
        return _sort_list([_sort_list(g) for g in got]) == _sort_list([_sort_list(e) for e in exp])
    if mode == "float":
        return _feq(got, exp)
    if mode == "palin":
        s = raw[0]
        return isinstance(got, str) and got == got[::-1] and got in s and len(got) == len(exp)
    if mode == "balbst":
        nums = raw[0]
        root = _mk_tree(got) if isinstance(got, list) else None
        ino = []

        def walk(n):
            if n is None:
                return 0
            l = walk(n.left)
            ino.append(n.val)
            r = walk(n.right)
            if l < 0 or r < 0 or abs(l - r) > 1:
                return -1
            return max(l, r) + 1

        ok = walk(root) >= 0
        return ok and ino == nums
    return got == exp


def _feq(a, b):
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_feq(x, y) for x, y in zip(a, b))
    if a is None or b is None:
        return a is None and b is None
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) < 1e-5
    return a == b


def _show(v):
    try:
        return json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    except Exception:
        return repr(v)


_SCR_SRC = []


def _tb(e):
    lines = []
    tb = traceback.extract_tb(e.__traceback__)
    for fr in tb:
        if fr.filename in ("solution.py", "scratch.py"):
            srcs = _SRC if fr.filename == "solution.py" else _SCR_SRC
            src = srcs[fr.lineno - 1].strip() if 0 < fr.lineno <= len(srcs) else ""
            where = "" if fr.filename == "solution.py" and not _SCR_SRC else ("解法" if fr.filename == "solution.py" else "草稿")
            lines.append("  %s第 %d 行：%s" % (where, fr.lineno, src))
    msg = "%s: %s" % (type(e).__name__, e)
    if isinstance(e, RecursionError):
        msg += "（递归太深了，检查一下递归有没有出口）"
    return "\n".join(lines[-4:] + [msg])


def _call(spec, ns, raw):
    raw = copy.deepcopy(raw)
    ctx = {}
    if spec.get("kind") == "design":
        cls = ns.get(spec["cls"])
        if cls is None:
            raise _Bad("没有找到类 %s，类名要和题目一致" % spec["cls"])
        ops, args = raw["ops"], raw["args"]
        obj = cls(*args[0])
        outs = [None]
        for op, a in zip(ops[1:], args[1:]):
            outs.append(_norm(getattr(obj, op)(*a)))
        return outs
    sol_cls = ns.get("Solution")
    if sol_cls is None:
        raise _Bad("没有找到 class Solution")
    fn = getattr(sol_cls(), spec["fn"], None)
    if fn is None:
        raise _Bad("Solution 里没有方法 %s，方法名要和题目一致" % spec["fn"])
    prep = spec.get("prep")
    if prep == "cyc":
        arr, pos = raw
        nodes = _mk_list_nodes(arr)
        if pos >= 0 and nodes:
            nodes[-1].next = nodes[pos]
        ctx["nodes"] = nodes
        args = [nodes[0] if nodes else None]
    elif prep == "inter":
        iv, A, B, sa, sb = raw
        an = _mk_list_nodes(A)
        if iv:
            bn = _mk_list_nodes(B[:sb])
            if bn:
                bn[-1].next = an[sa]
                hb = bn[0]
            else:
                hb = an[sa]
        else:
            bn = _mk_list_nodes(B)
            hb = bn[0] if bn else None
        args = [an[0] if an else None, hb]
    elif prep == "lca":
        t, p, q = raw
        root = _mk_tree(t)
        args = [root, _find(root, p), _find(root, q)]
    else:
        args = []
        for typ, v in zip(spec["args"], raw):
            if typ == "L":
                args.append(_mk_list(v))
            elif typ == "T":
                args.append(_mk_tree(v))
            elif typ == "LL":
                args.append([_mk_list(x) for x in v])
            elif typ == "R":
                h, nodes = _mk_random(v)
                ctx["nodes"] = nodes
                args.append(h)
            else:
                args.append(v)
    res = fn(*args)
    out = spec.get("out", "v")
    if out == "L":
        return _list_out(res)
    if out == "T":
        return _tree_out(res)
    if out == "R":
        return _random_out(res, ctx["nodes"])
    if out == "val":
        return None if res is None else res.val
    if out == "idx":
        if res is None:
            return -1
        for i, n in enumerate(ctx["nodes"]):
            if n is res:
                return i
        raise _Bad("返回的结点不在原链表里")
    if out == "arg0":
        typ = spec["args"][0]
        if typ == "T":
            return _tree_out(args[0])
        return _norm(args[0])
    return _norm(res)


def _input_text(spec, raw):
    if spec.get("kind") == "design":
        return "操作：" + _show(raw["ops"]) + "\n参数：" + _show(raw["args"])
    names = spec.get("show") or spec.get("params") or []
    return ", ".join("%s = %s" % (n, _show(v)) for n, v in zip(names, raw))


def run_case(code, spec, raw):
    ns = dict(_BASE)
    ns["__name__"] = "solution"
    exec(compile(code, "solution.py", "exec"), ns)
    return _call(spec, ns, raw)


def run_all(code, spec_json, only=-1):
    spec = json.loads(spec_json) if isinstance(spec_json, str) else spec_json
    global _SRC
    _SRC = code.split("\n")
    try:
        compile(code, "solution.py", "exec")
    except SyntaxError as e:
        return json.dumps({"compile": "语法错误（第 %s 行）：%s\n%s" % (e.lineno, e.msg, (e.text or "").rstrip())}, ensure_ascii=False)
    results = []
    tle = False
    for i, t in enumerate(spec["tests"]):
        if only >= 0 and i != only:
            continue
        if tle:
            results.append({"i": i, "input": _input_text(spec, t["in"]), "expected": _show(t["out"]), "ok": False, "err": "前面的测试超时了，这个没有运行。"})
            continue
        raw, exp = t["in"], t["out"]
        r = {"i": i, "input": _input_text(spec, raw), "expected": _show(exp)}
        old = sys.stdout
        buf = io.StringIO()
        sys.stdout = buf
        try:
            sys.settrace(_tracer(_time.time() + 2.5))
            try:
                got = run_case(code, spec, raw)
            finally:
                sys.settrace(None)
            r["got"] = _show(got)
            r["ok"] = bool(_cmp(spec.get("cmp", "eq"), got, exp, raw))
        except _TLE:
            tle = True
            r["ok"] = False
            r["err"] = "运行超过 2.5 秒被停下：可能有死循环（检查 while 的条件、指针有没有移动），或者算法太慢。"
        except _Bad as e:
            r["ok"] = False
            r["err"] = str(e)
        except Exception as e:
            r["ok"] = False
            r["err"] = _tb(e)
        finally:
            sys.stdout = old
        o = buf.getvalue()
        if o:
            r["stdout"] = o[:1500]
        results.append(r)
    return json.dumps({"results": results}, ensure_ascii=False)


make_list = _mk_list
list_vals = _list_out
make_tree = _mk_tree
tree_vals = _tree_out


def _pretty(v):
    try:
        if isinstance(v, ListNode):
            return "链表：" + " -> ".join(repr(x) for x in _list_out(v))
        if isinstance(v, TreeNode):
            return "二叉树（层序）：" + _show(_tree_out(v))
    except Exception:
        pass
    return repr(v)


_SCRATCH = {}


def reset_scratch():
    _SCRATCH.clear()


def run_snippet(sol, snippet, include):
    global _SRC, _SCR_SRC
    import ast
    if not _SCRATCH:
        _SCRATCH.update(_BASE)
        _SCRATCH["__name__"] = "__main__"
    out = io.StringIO()
    old, olderr = sys.stdout, sys.stderr
    sys.stdout = sys.stderr = out
    res = {"value": None, "err": None}
    _SRC = sol.split("\n")
    _SCR_SRC = snippet.split("\n")
    try:
        try:
            if include and sol.strip():
                try:
                    solc = compile(sol, "solution.py", "exec")
                except SyntaxError as e:
                    raise _Bad("编辑器里的解法代码有语法错误（第 %s 行：%s），还没写完的话可以先取消勾选“载入解法代码”。" % (e.lineno, e.msg))
            tree = ast.parse(snippet, "scratch.py")
            last = None
            if tree.body and isinstance(tree.body[-1], ast.Expr):
                last = ast.Expression(tree.body.pop().value)
            sys.settrace(_tracer(_time.time() + 5.0, ("solution.py", "scratch.py")))
            try:
                if include and sol.strip():
                    exec(solc, _SCRATCH)
                exec(compile(tree, "scratch.py", "exec"), _SCRATCH)
                if last is not None:
                    v = eval(compile(last, "scratch.py", "eval"), _SCRATCH)
                    if v is not None:
                        res["value"] = _pretty(v)
            finally:
                sys.settrace(None)
        except _TLE:
            res["err"] = "运行超过 5 秒被停下：可能有死循环。"
        except _Bad as e:
            res["err"] = str(e)
        except SyntaxError as e:
            res["err"] = "草稿第 %s 行有语法错误：%s\n%s" % (e.lineno, e.msg, (e.text or "").rstrip())
        except Exception as e:
            res["err"] = _tb(e)
    finally:
        sys.stdout, sys.stderr = old, olderr
        _SCR_SRC = []
    res["out"] = out.getvalue()[:20000]
    return json.dumps(res, ensure_ascii=False)


_BASE = {k: v for k, v in globals().items() if not k.startswith("__") and k not in ("run_snippet", "reset_scratch", "_SCRATCH")}
