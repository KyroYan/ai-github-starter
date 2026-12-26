# 2. 让 AI 连上 GitHub

开始前，你应该已经有了自己的私有仓库 `my-github`。还没有的话，先做 [首页的第 2 步](../../README.zh-CN.md#开始三步)。

## 选一条路

| 你的情况 | 走哪条路 |
|---|---|
| 在网页或手机上用 AI，不想装软件 | A. 云端连接 |
| AI 装在自己电脑上，能操作文件 | B. 电脑连接 |
| AI 只能聊天 | C. 手动操作 |

不知道选哪条，就选 A。

## A. 云端连接

共同的道理：授权分成两件事，**登录你的账号**，和**允许它进哪几个仓库**。很多人只做了第一件，所以 AI 看不到私有仓库。

**Claude**（需要包含 Claude Code 的付费方案）

1. 打开 https://claude.ai/code 并登录。
2. 按提示连接 GitHub，同意授权。
3. 安装 [Claude GitHub App](https://github.com/apps/claude/installations/new)。选 **Only select repositories**，只勾 `my-github`。
4. 回到 claude.ai/code，在输入框附近的仓库选择处选中 `my-github`。

**ChatGPT / Codex**

1. 打开 ChatGPT 网页版或桌面版，新建对话，在 **Work in** 里选 **Cloud**。
2. 在环境设置里找到 **Repositories**，点 **Manage**，按提示连接 GitHub。
3. 选中 `my-github`。能不能用、有多少额度，取决于你的方案。

**其他 AI**

在它的设置里找 “GitHub”“Connectors” 或 “Integrations”。同样只允许它进 `my-github`。

## B. 电脑连接

把这段话发给电脑上的 AI：

```text
请帮我把这台电脑连上 GitHub。先检查有没有安装 Git 和 GitHub CLI；没有的话，告诉我要装什么、来源是哪里，我同意后再装。然后用 GitHub CLI 的网页登录方式让我自己登录，不要向我要密码或令牌。再把 Git 的提交邮箱设成我的 GitHub noreply 邮箱。最后把我的私有仓库 my-github 下载到一个新文件夹，列出里面的文件给我看。
```

AI 背后做的是这些，你不用自己敲：

```text
winget install --id Git.Git -e --source winget
winget install --id GitHub.cli --source winget
gh auth login
gh repo clone 你的用户名/my-github
```

前两行是 Windows 的安装方法。装完要**关掉旧的命令窗口，重新开一个**，不然会提示找不到 `gh`。苹果电脑的装法见 [GitHub CLI 官网](https://cli.github.com)。

登录时，它会给你一串一次性代码，并打开 GitHub 网页。请看清网址是 `github.com`，再自己输入。这种登录通常能操作你账号下的所有仓库，比 A 的范围大，所以只在自己的电脑上用。

## C. 手动操作

把 [AGENTS.md](../../AGENTS.zh-CN.md) 的内容整段发给 AI，再说：“你不能直接操作我的 GitHub，请一步一步告诉我在网页上点哪里。”

在仓库页面点 **Add file**，可以新建或上传文件；打开一个文件后点铅笔图标，可以修改。改完点 **Commit changes**，就是存档。

## 检查有没有连上

把这句话发给 AI：

```text
请列出我 my-github 仓库里的文件，并确认它是不是私有的。先不要改任何东西。
```

它说出的文件和你在网页上看到的一样，就连上了。然后发：

```text
请读 my-github 仓库里的 AGENTS.md，按里面的规则当我的 GitHub 运营官。我是纯新手，先看看我做到哪一步了，再带我做下一步，一次只带一步。
```

## 看不到仓库怎么办

1. 打开 https://github.com/settings/installations ，找到你用的 AI，点 **Configure**。
2. 看 `my-github` 有没有在允许的名单里。没有就加上，然后保存。
3. 回到 AI 那边刷新，或新建一个对话。
4. 还是不行，检查 GitHub 网页上登录的是不是同一个账号。

下一步：[存第一个档，再回档一次](3-save-and-undo.md)。

官方说明：[Claude Code 云端](https://code.claude.com/docs/en/web-quickstart) · [Codex 云端](https://learn.chatgpt.com/docs/environments/cloud-environments) · [GitHub CLI](https://docs.github.com/en/github-cli/github-cli/quickstart)
