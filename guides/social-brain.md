---
name: social-brain-install
description: Install Social Brain, the tool your AI uses to plan and publish on your own social accounts. Paste this file into your AI chat after you download it: your AI checks the file, then follows the full guide inside, shows every change first, and asks before it writes anything.
---

# Social Brain 1.12.20: install

Social Brain is the tool your AI uses to plan and publish on your own social accounts.

**This is the short page. The full guide is inside your download, in the file `social-brain-mcp/INSTALL.md`, next to the prompts for your AI (`START_PROMPT.md`). That is the one to follow: if it says this page has the same text, or a newer one, go on with the one in your download.**

## 1. What you need

- A computer with Python 3.10 or newer. A Mac comes with an older one: install a newer Python from https://www.python.org/downloads/ first.
- Your Vibedna licence key: it starts with `vbd_` and it is in your purchase email. With a membership, it is in the email that welcomed you to the plan.
- The social accounts you want to connect.
- An AI app that can work with files on your computer, like Claude Code. It does the setup with you.
- Only for Reels: ffmpeg.

## 2. Download it

Open https://vibedna.ai/library, sign in with the email you bought with and tap Download on Social Brain. With the Vibedna connector, ask your AI for the download link of `social-brain`.

## 3. Check the file

The file is `social-brain-mcp-1.12.20.zip`. Its sha256 must be the one listed at https://vibedna.ai/installs/checksums.txt

```
Windows:  certutil -hashfile social-brain-mcp-1.12.20.zip SHA256
Mac:      shasum -a 256 social-brain-mcp-1.12.20.zip
Linux:    sha256sum social-brain-mcp-1.12.20.zip
```

If it is different, delete the file and download it again.

## 4. Set it up

Unzip it into a new folder, open your AI there and paste this:

```
Read social-brain-mcp/INSTALL.md in this folder and set up Social Brain with me, one step at a time. Show me each command before you run it and wait for my yes.
```

When it is installed, open `social-brain-mcp/START_PROMPT.md` and paste its first prompt.

Type your licence key and any other key yourself, in the place the guide points you to, never in the chat.

## 5. Help

Write to us from the chat on https://vibedna.ai and say it is about Social Brain. Never send a key.
