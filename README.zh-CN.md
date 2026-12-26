# 零基础 GitHub 运营包

[English](README.md) | **简体中文**

**不会写代码，也能靠一个 AI 把自己的 GitHub 管起来。**

你负责做决定，AI 负责动手。你不用背命令，也不用先弄懂 Git。

## 跟着做完，你会有

- 一个设好安全保护的 GitHub 账号
- 一个只有你能看到的私有仓库，所有东西都有存档，改坏了能找回
- 一个知道规矩的 AI：公开、合并、删除之前一定先问你
- 一个像样的个人主页，和你的第一个公开项目
- 每天一份为你挑选的 GitHub 寻宝日报

## 开始：三步

**第 1 步：注册 GitHub，打开安全保护。** 这一步只能你自己做，照着 [教程 1](guides/zh/1-sign-up-and-security.md) 点。

**第 2 步：复制一份给自己。** 登录后回到本页，点文件列表上方的 **Use this template** → **Create a new repository**，名字填 `my-github`，可见范围选 **Private（私有）**，再点 **Create repository from template**。

**第 3 步：让 AI 接手。** 照着 [教程 2](guides/zh/2-connect-your-ai.md) 把 AI 连到你刚复制的 `my-github`，然后把这句话发给它：

```text
请读我 my-github 仓库里的 AGENTS.md，按里面的规则当我的 GitHub 运营官。我是纯新手，先看看我做到哪一步了，再带我做下一步，一次只带一步。
```

后面的事，跟着 AI 走就行。

## 全部教程

| 教程 | 做完的标志 |
|---|---|
| [1. 注册和安全](guides/zh/1-sign-up-and-security.md) | 能登录，双重验证和邮箱保护都打开了 |
| [2. 让 AI 连上 GitHub](guides/zh/2-connect-your-ai.md) | AI 能说出你的私有仓库里有哪些文件 |
| [3. 存第一个档，再回档一次](guides/zh/3-save-and-undo.md) | 你亲眼看到改动被存下，又被找回 |
| [4. 布置门面](guides/zh/4-your-profile.md) | 别人打开你的主页，知道你是谁、在做什么 |
| [5. 公开第一个项目](guides/zh/5-first-public-project.md) | 检查通过，你点头后才公开 |
| [6. 每日寻宝和试用](guides/zh/6-daily-digest.md) | 收到第一份日报 |
| [7. 日常运维](guides/zh/7-upkeep.md) | 每周花几分钟做一次体检 |

遇到问题先看 [常见问题](guides/zh/faq.md)。

## 平时可以直接这样说

- “把这个文件夹存到我的 GitHub，先放私有。”
- “存个档，备注：标题改好了。”
- “昨天那一版更好，帮我找回来。”
- “有人给我提了 Issue，用大白话告诉我他想要什么。”
- “我想公开这个项目，先帮我检查。”
- “给我的 GitHub 做个每周体检。”

## 哪些 AI 能用

能读写文件并连上 GitHub 的 AI 助手都适合。规则写在 `AGENTS.md` 里，很多 AI 都会自动读这个文件。只能聊天、不能动手的 AI 也能用，不过要由你在网页上点按钮，它在旁边指路。

## 文件都是干什么的

| 位置 | 作用 |
|---|---|
| `AGENTS.md` | AI 的工作规则，AI 以这份英文版为准 |
| `AGENTS.zh-CN.md` | 同一份规则的中文对照，给你看的 |
| `CLAUDE.md`、`GEMINI.md` | 两张“指路牌”。Claude Code 和 Gemini CLI 默认先找自己名字的文件，里面只有一行，让它们去读 `AGENTS.md`。不用改，也不用删 |
| `guides/zh/` | 给你看的步骤（英文版在 `guides/en/`） |
| `templates/` | 个人主页、项目说明书、日报等现成格式 |
| `tools/radar.py` | 找出 GitHub 上最近热门和新出现的项目 |
| `tools/topics.txt` | 你关心什么，写在这里 |
| `tools/check_before_publish.py` | 公开前查找密钥、邮箱、电脑路径等 |
| `digests/` | 每天的寻宝日报 |
| `examples/` | 一份虚构的日报，给你看看成品 |

两个工具都只需要 Python 3.9 或更新版本，不用装别的东西。

## 许可证

[MIT](LICENSE)：可以随便用、随便改，保留许可证里的版权声明就行。
