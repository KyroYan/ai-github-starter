# 零基础 GitHub 运营包

**不会写代码，也能靠一个 AI 把自己的 GitHub 管起来。**

你负责做决定，AI 负责动手。你不用背命令，也不用先弄懂 Git。

> **English:** A starter kit for complete beginners who want to run their own GitHub with the help of an AI agent (Claude, Codex, Gemini, Cursor or others). It contains step-by-step guides, a rule file your agent reads (`AGENTS.md`), ready-made templates, a pre-publish privacy check and a daily "interesting repos" digest. The guides are in Chinese for now.

## 跟着做完，你会有

- 一个设好安全保护的 GitHub 账号
- 一个只有你能看到的私有仓库，所有东西都有存档，改坏了能找回
- 一个知道规矩的 AI：公开、合并、删除之前一定先问你
- 一个像样的个人主页，和你的第一个公开项目
- 每天一份为你挑选的 GitHub 寻宝日报

## 开始：三步

**第 1 步：注册 GitHub，打开安全保护。** 这一步只能你自己做，照着 [教程 1](教程/1-注册和安全.md) 点。

**第 2 步：复制一份给自己。** 登录后回到本页，点文件列表上方的 **Use this template** → **Create a new repository**，名字填 `my-github`，可见范围选 **Private（私有）**，再点 **Create repository from template**。

**第 3 步：让 AI 接手。** 照着 [教程 2](教程/2-让AI连上GitHub.md) 把 AI 连到你刚复制的 `my-github`，然后把这句话发给它：

```text
请读我 my-github 仓库里的 AGENTS.md，按里面的规则当我的 GitHub 运营官。我是纯新手，先看看我做到哪一步了，再带我做下一步，一次只带一步。
```

后面的事，跟着 AI 走就行。

## 全部教程

| 教程 | 做完的标志 |
|---|---|
| [1. 注册和安全](教程/1-注册和安全.md) | 能登录，双重验证和邮箱保护都打开了 |
| [2. 让 AI 连上 GitHub](教程/2-让AI连上GitHub.md) | AI 能说出你的私有仓库里有哪些文件 |
| [3. 存第一个档，再回档一次](教程/3-存档和回档.md) | 你亲眼看到改动被存下，又被找回 |
| [4. 布置门面](教程/4-布置门面.md) | 别人打开你的主页，知道你是谁、在做什么 |
| [5. 公开第一个项目](教程/5-公开第一个项目.md) | 检查通过，你点头后才公开 |
| [6. 每日寻宝和试用](教程/6-每日寻宝和试用.md) | 收到第一份日报 |
| [7. 日常运维](教程/7-日常运维.md) | 每周花几分钟做一次体检 |

遇到问题先看 [常见问题](教程/常见问题.md)。

## 平时可以直接这样说

- “把这个文件夹存到我的 GitHub，先放私有。”
- “存个档，备注：标题改好了。”
- “昨天那一版更好，帮我找回来。”
- “有人给我提了 Issue，用大白话告诉我他想要什么。”
- “我想公开这个项目，先帮我检查。”
- “给我的 GitHub 做个每周体检。”

## 哪些 AI 能用

能读写文件并连上 GitHub 的 AI 助手都适合。规则写在通用的 `AGENTS.md` 里，`CLAUDE.md` 和 `GEMINI.md` 只负责把 Claude Code 和 Gemini CLI 引到同一份规则。只能聊天、不能动手的 AI 也能用，不过要由你在网页上点按钮，它在旁边指路。

## 文件都是干什么的

| 位置 | 作用 |
|---|---|
| `AGENTS.md` | AI 的工作规则 |
| `教程/` | 给你看的步骤 |
| `模板/` | 个人主页、项目说明书、日报等现成格式 |
| `工具/寻宝.py` | 找出 GitHub 上最近热门和新出现的项目 |
| `工具/我的主题.txt` | 你关心什么，写在这里 |
| `工具/公开前检查.py` | 公开前查找密钥、邮箱、电脑路径等 |
| `日报/` | 每天的寻宝日报 |
| `示例/` | 一份虚构的日报，给你看看成品 |

两个工具都只需要 Python 3.9 或更新版本，不用装别的东西。

## 许可证

[MIT](LICENSE)：可以随便用、随便改，保留许可证里的版权声明就行。
