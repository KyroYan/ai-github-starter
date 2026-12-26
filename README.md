# AI GitHub Starter

**English** | [简体中文](README.zh-CN.md)

**Run your own GitHub with the help of an AI agent, even if you have never written a line of code.**

You make the decisions. Your AI does the work. You don't need to memorize commands or understand Git first.

## What you will have at the end

- A GitHub account with its security settings turned on
- A private repository that only you can see, where every change is saved and can be undone
- An AI that knows the rules: it always asks before it publishes, merges or deletes anything
- A tidy profile page and your first public project
- A daily digest of GitHub projects picked for you

## Get started in three steps

**Step 1: Sign up for GitHub and turn on the security settings.** Only you can do this one. Follow [Guide 1](guides/en/1-sign-up-and-security.md).

**Step 2: Make your own copy.** Sign in, come back to this page, and click **Use this template** → **Create a new repository** above the file list. Name it `my-github`, choose **Private**, then click **Create repository from template**.

**Step 3: Hand over to your AI.** Follow [Guide 2](guides/en/2-connect-your-ai.md) to connect your AI to `my-github`, then send it this:

```text
Please read AGENTS.md in my my-github repository and act as my GitHub operator under those rules. I am a complete beginner. Check which step I have reached, then walk me through the next one, one step at a time.
```

From here, just follow your AI.

## All guides

| Guide | You are done when |
|---|---|
| [1. Sign up and security](guides/en/1-sign-up-and-security.md) | You can sign in, and two-factor authentication and email privacy are on |
| [2. Connect your AI](guides/en/2-connect-your-ai.md) | Your AI can tell you which files are in your private repository |
| [3. Save once, then undo](guides/en/3-save-and-undo.md) | You have seen a change saved and then brought back |
| [4. Set up your profile](guides/en/4-your-profile.md) | A visitor can tell who you are and what you do |
| [5. Publish your first project](guides/en/5-first-public-project.md) | The checks pass, and it goes public only after you say yes |
| [6. Daily digest and trying projects](guides/en/6-daily-digest.md) | You have received your first digest |
| [7. Upkeep](guides/en/7-upkeep.md) | You have done one weekly checkup |

Stuck? See the [FAQ](guides/en/faq.md).

## Things you can simply say

- "Save this folder to my GitHub. Keep it private for now."
- "Save a version. Note: fixed the title."
- "Yesterday's version was better. Bring it back."
- "Someone opened an issue. Tell me in plain words what they want."
- "I want to make this project public. Check it first."
- "Give my GitHub its weekly checkup."

## Which AI can I use?

Any AI agent that can read and write files and connect to GitHub, such as Claude, Codex, Gemini or Cursor. The rules live in `AGENTS.md`, a file many agents read automatically. A chat-only AI works too, but you will click the buttons while it tells you where they are.

## What is in here

| File or folder | What it is for |
|---|---|
| `AGENTS.md` | The rules your AI follows ([Chinese version](AGENTS.zh-CN.md)) |
| `CLAUDE.md`, `GEMINI.md` | Signposts. Claude Code and Gemini CLI look for a file with their own name first, so each of these has one line sending them to `AGENTS.md`. Leave them as they are |
| `guides/` | Step-by-step guides for you, in English and Chinese |
| `templates/` | Formats for a profile page, a project README and the digest |
| `tools/radar.py` | Finds popular and new projects on GitHub |
| `tools/topics.txt` | Where you write what you are interested in |
| `tools/check_before_publish.py` | Looks for keys, emails, personal file paths and more before you publish |
| `digests/` | Your daily digests |
| `examples/` | A made-up digest, so you can see the result |

Both tools need only Python 3.9 or later. There is nothing else to install.

## License

[MIT](LICENSE). Use it and change it freely, as long as you keep the copyright notice.
