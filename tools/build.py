import json, re, inspect, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import harness as H
from gen_a import P
import gen_b, gen_c, gen_d, gen_e  # noqa: register problems
from en import EN

ORDER = ["哈希", "双指针", "滑动窗口", "子串", "普通数组", "矩阵", "链表", "二叉树", "图论", "回溯",
         "二分查找", "栈", "堆", "贪心", "动态规划", "多维动态规划", "技巧"]

assert len(P) == 100, len(P)
assert len(set(p["id"] for p in P)) == 100

LIST_HDR = """# 链表结点的定义（网站已经帮你定义好，直接用）：
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
"""
TREE_HDR = """# 二叉树结点的定义（网站已经帮你定义好，直接用）：
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
"""
RAND_HDR = """# 结点的定义（网站已经帮你定义好，直接用）：
# class Node:
#     def __init__(self, x, next=None, random=None):
#         self.val = int(x)
#         self.next = next
#         self.random = random
"""


def starter(p):
    ref = p["ref"]
    lines = ref.split("\n")
    out = []
    if p["kind"] == "design":
        cls = p["cls"]
        in_cls = False
        for ln in lines:
            if ln.startswith("class "):
                in_cls = ln.startswith("class " + cls)
                if in_cls:
                    out.append("class %s:" % cls)
                continue
            if in_cls and re.match(r"^    def (\w+)", ln):
                name = re.match(r"^    def (\w+)", ln).group(1)
                if name.startswith("_") and name != "__init__":
                    continue
                if out[-1] != "class %s:" % cls:
                    out.append("")
                out.append(ln)
                out.append("        pass")
    else:
        out.append("class Solution:")
        for ln in lines:
            if re.match(r"^    def ", ln):
                out.append(ln)
                out.append("        ")
                break
    hdr = ""
    if "ListNode" in ref or p["prep"] in ("cyc", "inter"):
        hdr = LIST_HDR
    if "TreeNode" in ref:
        hdr = TREE_HDR
    if "Node(" in ref and p["id"] == 138:
        hdr = RAND_HDR
    return hdr + "\n".join(out) + "\n"


data = []
P.sort(key=lambda p: ORDER.index(p["cat"]))
for p in P:
    spec = {k: p[k] for k in ("kind", "args", "out", "cmp", "prep", "cls", "show") if p.get(k) is not None}
    if p["kind"] != "design":
        m = re.search(r"^    def (\w+)\(self(.*?)\)", p["ref"], re.M)
        spec["fn"] = m.group(1)
        ns = dict(H._BASE)
        exec(p["ref"], ns)
        sig = inspect.signature(getattr(ns["Solution"], spec["fn"]))
        params = [n for n in sig.parameters if n != "self"]
        spec["params"] = params
        if spec.get("args") is None:
            spec["args"] = ["v"] * len(params)
    tests = []
    for raw in p["tests"]:
        got = H.run_case(p["ref"], spec, raw)
        tests.append({"in": raw, "out": got})
    spec["tests"] = tests
    res = json.loads(H.run_all(p["ref"], spec))
    bad = [r for r in res["results"] if not r["ok"]]
    if bad:
        print("REF FAIL", p["id"], bad)
        sys.exit(1)
    # starter should compile and fail gracefully
    st = starter(p)
    sres = json.loads(H.run_all(st, spec))
    assert "results" in sres or "compile" in sres, p["id"]
    if "compile" in sres:
        print("STARTER COMPILE", p["id"], sres)
    item = dict(id=p["id"], slug=p["slug"], t=p["t"], cat=p["cat"], d=p["d"], desc=p["desc"], en=EN[p["id"]],
                starter=st, ref=p["ref"], **spec)
    data.append(item)

harness_src = open(os.path.join(HERE, "harness.py"), encoding="utf-8").read()
json.dump({"cats": ORDER, "harness": harness_src, "problems": data},
          open(os.path.join(ROOT, "problems.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("ok", len(data))
for c in ORDER:
    print(c, sum(1 for d in data if d["cat"] == c))
