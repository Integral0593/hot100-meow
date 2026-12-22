# 喵喵刷题 · Hot 100

陪你刷 LeetCode Hot 100 的练习网站。每道题按四步走：

1. **手推例子**：先拿一个小例子手动算一遍，说清每一步为什么这么做，不写代码。
2. **口述思路**：用自己的话讲出完整解法。
3. **分块写代码**：按功能块一块一块自己写，在浏览器里直接运行测试。
4. **合上答案重做**：独立复述思路，再在空白编辑器里重写一遍。独立写对才算掌握。

还有：浏览器内运行 Python 测试、Python 草稿区、今日任务与复习安排、数据统计、成就陈列柜，以及一群猫。

## 两个版本能用的功能

| 功能 | 在 Claude 里打开 | 普通网页（如 GitHub Pages） |
| --- | --- | --- |
| 题目、四步流程、运行测试、草稿区 | ✓ | ✓ |
| 统计、成就、今日任务 | ✓ | ✓ |
| 猫老师一问一答引导 | ✓（用 Claude） | ✓（需要填自己的 Anthropic API Key） |
| 进度保存到账号、多设备同步 | ✓ | ✗（只保存在当前浏览器） |

## 在 Claude 以外使用猫老师

在 GitHub Pages 等普通网页里打开时，点首页底部或做题页顶部的 **AI 设置**，填入自己的 Anthropic API Key：

- Key 只保存在当前浏览器的 localStorage 里，网页直接用它请求 `api.anthropic.com`（带 `anthropic-dangerous-direct-browser-access` 请求头），不经过任何第三方服务器。
- 费用记在 Key 所属的 Anthropic 账户上。可以在 [Anthropic Console](https://console.anthropic.com/settings/keys) 创建 Key，并设置用量上限。
- 模型可选 Sonnet 5.5（默认）、Haiku 5.5、Opus 5.5，或者自己填模型名。
- 不要在公用电脑上保存 Key；设置窗口里可以一键清除。

## 本地运行

页面需要通过 HTTP 访问（直接双击 `index.html` 打不开题库）：

```bash
python3 -m http.server 8000
# 然后打开 http://localhost:8000/
```

## 目录结构

```
index.html        网站本体（样式和脚本都在这一个文件里）
problems.json     题库：100 道题的中文简述、英文简述、函数签名、测试用例、参考解法，以及测试运行器
py/               Python 运行环境（Pyodide 0.26.4），随网站一起加载
tools/            生成题库的脚本
  gen_a.py … gen_e.py   每道题的题意、参考解法、测试输入（按题型分文件）
  en.py                 英文题意
  harness.py            在浏览器里运行测试、比对答案的 Python 代码
  build.py              用参考解法算出每个测试的标准答案，校验后生成 problems.json
```

## 修改题库

改完 `tools/` 里的文件后重新生成：

```bash
python3 tools/build.py
```

脚本会用参考解法跑一遍所有测试来生成标准答案；任何一道参考解法没通过都会报错停止。

## 说明

- 题目描述是自己写的中文和英文简述，不是力扣原文；每道题都附有力扣中国站的原题链接，细节以原题为准。
- `py/` 里是 [Pyodide](https://pyodide.org) 0.26.4 的运行文件，版权和许可以 Pyodide 官方为准。其中 Python 标准库原本是 `python_stdlib.zip`，因为 Claude 的网页托管不接受 `.zip` 文件，这里存成了 base64 文本 `python_stdlib.b64.txt`，由页面在加载时还原。
- 代码编辑器 CodeMirror 5 从 cdnjs 加载，字体从 Google Fonts 加载。
