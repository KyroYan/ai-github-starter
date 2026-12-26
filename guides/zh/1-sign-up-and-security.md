# 1. 注册和安全

这一步只能你自己做。不要把密码、验证码或恢复码发给任何人，包括 AI。

## 先认识四个词

| 词 | 大白话 |
|---|---|
| 仓库（repository） | 一个带存档功能的项目文件夹 |
| 提交（commit） | 存一次档，附一句备注 |
| 分支（branch） | 复制出来的一条试验线，改坏了不影响正本 |
| 合并请求（pull request，简称 PR） | “我改好了，请你看看要不要放进正本” |

## 注册

1. 打开 https://github.com/signup ，按提示填写，也可以用 Google 或 Apple 账号注册。
2. 用户名会出现在你所有项目的网址里，别人都能看到。不想暴露真名就别用真名。
3. 去邮箱里完成验证。没验证的话，很多功能用不了。

## 打开双重验证

开了以后，别人就算知道密码也进不来。

1. 点右上角头像 → **Settings** → **Password and authentication**。
2. 找到双重验证（Two-factor authentication），按提示用手机验证器应用扫码。
3. **把恢复码（recovery codes）存到安全的地方**，比如密码管理器，或者打印出来。手机丢了要靠它登录。

## 藏好邮箱

存档会带上邮箱。项目一旦公开，别人就能看到。

1. 点右上角头像 → **Settings** → **Emails**。
2. 勾选 **Keep my email addresses private**。GitHub 会给你一个 `数字+用户名@users.noreply.github.com` 这样的替身邮箱。
3. 再勾选 **Block command line pushes that expose my email**，防止电脑上的存档带出真邮箱。

这只对以后的存档有效，以前的存档不会变，所以现在就设好。

## 做完的标志

能登录 GitHub，双重验证已打开，两个邮箱选项都勾上，恢复码已收好。

下一步：回到 [首页的第 2 步](../../README.zh-CN.md#开始三步)，复制一份给自己，然后看 [让 AI 连上 GitHub](2-connect-your-ai.md)。

官方说明：[注册账号](https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github) · [双重验证](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication) · [邮箱设置](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)
