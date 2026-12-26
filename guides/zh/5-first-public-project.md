# 5. 公开第一个项目

公开之后，全世界都能看，也能复制。**就算马上改回私有，别人已经复制走的也收不回来。** 所以宁可慢一点。

## 选什么

不一定要是代码。整理好的清单、模板、教程、AI 提示词都可以。选一个“别人拿去马上能用”的小东西。

不要公开：公司文件、客户资料、别人的私人信息、没有授权的图片音乐、直接搬来的别人的作品。

## 让 AI 准备

```text
我想公开“……”这个项目。请在一个全新的文件夹里准备，不要把 my-github 改成公开。照“templates/project-readme.md”写 README，然后运行公开前检查，把结果和将要公开的文件清单用大白话告诉我。我同意之前，不要公开。
```

## 你要看的六件事

- [ ] 说明书开头两句话，外行人能看懂这是什么、对谁有用。
- [ ] 没有密码、密钥、邮箱、手机号，也没有带用户名的电脑路径。
- [ ] 没有自己和别人的隐私，截图也看过了。
- [ ] 每个文件都是自己做的，或者对方的许可证允许放进来。
- [ ] 照说明书从头做一遍，能跑通。
- [ ] 选好了许可证。

**许可证**决定别人能怎么用。不放许可证，默认是保留所有权利，别人不能随便用。想让大家随便用、随便改，常见的选择是 MIT。拿不准就让 AI 用大白话比较，也可以看 https://choosealicense.com 。

## 公开

先放进一个单独的私有仓库，自己打开网页看一遍，再改成公开：

1. 打开 https://github.com/new ，填好项目名，选 **Private**，打开 **Add README**，点 **Create repository**。
2. 如果你的 AI 只能进你选中的仓库，把这个新仓库也加进名单，做法见 [教程 2 的最后一节](2-connect-your-ai.md#看不到仓库怎么办)。
3. 对 AI 说：“把准备好的文件放进这个新仓库，先保持私有。”然后打开网页从头看一遍。
4. 满意了，再到仓库页面 → **Settings** → 最下面的 **Danger Zone** → **Change visibility** → 按提示确认。

最后一步也可以对 AI 说：“我检查过了，同意公开这个仓库。”

公开后，在仓库首页右侧 **About** 旁点齿轮，写一句介绍，加几个主题标签（Topics），方便别人搜到。

## 不小心公开了密钥

1. **先去发放密钥的网站，把它作废并换新的。** 只从 GitHub 上删掉没有用，旧存档里还有。
2. 再让 AI 照 [官方说明](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) 清理。

GitHub 默认会拦住一部分推送到公开仓库的密钥，但不是全部，不能只靠它。

下一步：[每日寻宝和试用](6-daily-digest.md)。

官方说明：[改变仓库可见范围](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility) · [许可证](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
