---
name: godot-install
description: Install Godot Vibe, the tool your AI uses to build Godot 4 games with you. Paste this file into your AI chat after you download it: your AI checks the file, then follows the full guide inside, shows every change first, and asks before it writes anything.
---

# Godot Vibe 1.1.8: install

Godot Vibe is the tool your AI uses to build Godot 4 games with you.

**This is the short page. The full guide is inside your download, in the file `godot-vibe-mcp/INSTALL.md`, next to the prompts for your AI (`START_PROMPT.md`). That is the one to follow: if it says this page has the same text, or a newer one, go on with the one in your download.**

## 1. What you need

- A computer with Python 3.10 or newer.
- Godot 4, to run your game.
- Your Vibedna licence key: it starts with `vbd_` and it is in your purchase email. With a membership, it is in the email that welcomed you to the plan.
- An AI app that can work with files on your computer, like Claude Code. It does the setup with you.

## 2. Download it

Open https://vibedna.ai/library, sign in with the email you bought with and tap Download on Godot Vibe. With the Vibedna connector, ask your AI for the download link of `godot`.

## 3. Check the file

The file is `godot-vibe-mcp-1.1.8.zip`. Its sha256 must be the one listed at https://vibedna.ai/installs/checksums.txt

```
Windows:  certutil -hashfile godot-vibe-mcp-1.1.8.zip SHA256
Mac:      shasum -a 256 godot-vibe-mcp-1.1.8.zip
Linux:    sha256sum godot-vibe-mcp-1.1.8.zip
```

If it is different, delete the file and download it again.

## 4. Set it up

Unzip it into a new folder, open your AI there and paste this:

```
Read godot-vibe-mcp/INSTALL.md in this folder and set up Godot Vibe with me, one step at a time. Show me each command before you run it and wait for my yes.
```

When it is installed, open `godot-vibe-mcp/START_PROMPT.md` and paste its first prompt.

Type your licence key and any other key yourself, in the place the guide points you to, never in the chat.

## 5. Help

Write to us from the chat on https://vibedna.ai and say it is about Godot Vibe. Never send a key.
