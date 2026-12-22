---
name: cover-studio-install
description: Install Cover Studio, the cover studio your AI drives, square covers for your music, made on your own computer. Paste this file into your AI chat after you download it: your AI checks the file, then follows the full guide inside, shows every change first, and asks before it writes anything.
---

# Cover Studio 1.1.7: install

Cover Studio is the cover studio your AI drives: square covers for your music, made on your own computer. It is not sold alone: it comes with the AI Music Label System and with the Ultra membership.

**This is the short page. The full guide is inside your download, in the file `mcp/INSTALL.md`, next to the prompts for your AI (`START_PROMPT.md`). That is the one to follow: if it says this page has the same text, or a newer one, go on with the one in your download.**

## 1. What you need

- A computer with Python 3.10 or newer.
- Your Vibedna licence key: it starts with `vbd_` and it is in your purchase email. With a membership, it is in the email that welcomed you to the plan.
- An AI app that can work with files on your computer, like Claude Code. It does the setup with you.

## 2. Download it

Open https://vibedna.ai/library, sign in with the email you bought with and tap Download on Cover Studio. With the Vibedna connector, ask your AI for the download link of `cover-studio`.

## 3. Check the file

The file is `cover-studio-mcp-1.1.7.zip`. Its sha256 must be the one listed at https://vibedna.ai/installs/checksums.txt

```
Windows:  certutil -hashfile cover-studio-mcp-1.1.7.zip SHA256
Mac:      shasum -a 256 cover-studio-mcp-1.1.7.zip
Linux:    sha256sum cover-studio-mcp-1.1.7.zip
```

If it is different, delete the file and download it again.

## 4. Set it up

Unzip it into a new folder, open your AI there and paste this:

```
Read mcp/INSTALL.md in this folder and set up Cover Studio with me, one step at a time. Show me each command before you run it and wait for my yes.
```

When it is installed, open `mcp/START_PROMPT.md` and paste its first prompt.

Type your licence key and any other key yourself, in the place the guide points you to, never in the chat.

## 5. Help

Write to us from the chat on https://vibedna.ai and say it is about Cover Studio. Never send a key.
