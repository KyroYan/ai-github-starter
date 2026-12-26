# 2. Connect your AI to GitHub

You should already have your own private repository called `my-github`. If not, do [step 2 on the home page](../../README.md#get-started-in-three-steps) first.

## Pick a route

| Your situation | Route |
|---|---|
| You use AI on the web or your phone and don't want to install anything | A. Cloud |
| Your AI is installed on your computer and can work with files | B. Computer |
| Your AI can only chat | C. By hand |

Not sure? Choose A.

## A. Cloud

One idea explains most problems here. Access has two parts: **signing in to your account**, and **choosing which repositories the AI may enter**. Many people do only the first, so the AI can't see their private repository.

**Claude** (needs a paid plan that includes Claude Code)

1. Open https://claude.ai/code and sign in.
2. Connect GitHub when asked, and approve the request.
3. Install the [Claude GitHub App](https://github.com/apps/claude/installations/new). Choose **Only select repositories** and pick only `my-github`.
4. Go back to claude.ai/code and choose `my-github` in the repository selector near the input box.

**ChatGPT / Codex**

1. Open ChatGPT on the web or desktop, start a new chat, and choose **Cloud** under **Work in**.
2. In the environment settings, find **Repositories**, click **Manage**, and connect GitHub when asked.
3. Select `my-github`. Whether you can use this, and how much, depends on your plan.

**Other AIs**

Look for "GitHub", "Connectors" or "Integrations" in the settings. Again, allow only `my-github`.

## B. Computer

Send this to the AI on your computer:

```text
Please connect this computer to GitHub for me. First check whether Git and GitHub CLI are installed. If not, tell me what you want to install and where it comes from, and wait for my yes. Then use GitHub CLI's browser sign-in so that I sign in myself. Don't ask me for a password or token. Set the Git commit email to my GitHub noreply address. Finally, download my private my-github repository into a new folder and list its files for me.
```

This is what the AI does behind the scenes. You don't have to type it:

```text
winget install --id Git.Git -e --source winget
winget install --id GitHub.cli --source winget
gh auth login
gh repo clone YOUR-USERNAME/my-github
```

The first two lines are for Windows. After installing, **close the old command window and open a new one**, or `gh` won't be found. On a Mac, see the [GitHub CLI site](https://cli.github.com).

When you sign in, you get a one-time code and a GitHub page opens. Check that the address is `github.com`, then type the code in yourself. This kind of sign-in can usually reach every repository in your account, which is more than route A, so use it only on your own computer.

## C. By hand

Paste the whole of [AGENTS.md](../../AGENTS.md) to your AI and add: "You can't work on my GitHub directly. Tell me step by step where to click on the website."

On the repository page, **Add file** lets you create or upload files. To edit a file, open it and click the pencil icon. **Commit changes** saves your work.

## Check the connection

Send this to your AI:

```text
Please list the files in my my-github repository and confirm whether it is private. Don't change anything yet.
```

If its list matches what you see on the website, you're connected. Then send:

```text
Please read AGENTS.md in my my-github repository and act as my GitHub operator under those rules. I am a complete beginner. Check which step I have reached, then walk me through the next one, one step at a time.
```

## If your AI can't see the repository

1. Open https://github.com/settings/installations , find your AI, and click **Configure**.
2. Check that `my-github` is on the allowed list. If it isn't, add it and save.
3. Go back to your AI and refresh, or start a new chat.
4. Still nothing? Check that you are signed in to the same GitHub account in both places.

Next: [save once, then undo](3-save-and-undo.md).

Official docs: [Claude Code in the cloud](https://code.claude.com/docs/en/web-quickstart) · [Codex cloud](https://learn.chatgpt.com/docs/environments/cloud-environments) · [GitHub CLI](https://docs.github.com/en/github-cli/github-cli/quickstart)
