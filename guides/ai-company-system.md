---
name: ai-company-system-install
description: Install AI Company System, the tool that turns Claude Code sessions into the employees of a company you define, each with its own written manual. Paste this file into your AI chat after you download it: your AI checks the file, then follows the full guide inside, shows every change first, and asks before it writes anything.
---

# AI Company System 1.1.1: install

AI Company System is the tool that turns Claude Code sessions into the employees of a company you define, each with its own written manual.

**This is the short page. The full guide is inside your download, in the file `ai-company-system/engine/INSTALL.md`, next to the prompts for your AI (`START_PROMPT.md`). That is the one to follow: if it says this page has the same text, or a newer one, go on with the one in your download.**

## 1. What you need

- A computer with Python 3.10 or newer.
- Claude Code.
- Your Vibedna licence key: it starts with `vbd_` and it is in your purchase email. With a membership, it is in the email that welcomed you to the plan.

## 2. Download it

Open https://vibedna.ai/library, sign in with the email you bought with and tap Download on AI Company System. With the Vibedna connector, ask your AI for the download link of `ai-company-system`.

## 3. Check the file

The file is `ai-company-system-1.1.1.zip`. Its sha256 must be the one listed at https://vibedna.ai/installs/checksums.txt

```
Windows:  certutil -hashfile ai-company-system-1.1.1.zip SHA256
Mac:      shasum -a 256 ai-company-system-1.1.1.zip
Linux:    sha256sum ai-company-system-1.1.1.zip
```

If it is different, delete the file and download it again.

## 4. Set it up

Unzip it into a new folder, open your AI there and paste this:

```
Read ai-company-system/engine/INSTALL.md in this folder and set up AI Company System with me, one step at a time. Show me each command before you run it and wait for my yes.
```

When it is installed, open `ai-company-system/START_PROMPT.md` and paste its first prompt.

Type your licence key and any other key yourself, in the place the guide points you to, never in the chat.

## 5. Help

Write to us from the chat on https://vibedna.ai and say it is about AI Company System. Never send a key.
