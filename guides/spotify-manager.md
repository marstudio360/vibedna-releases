---
name: spotify-manager-install
description: Install Spotify Manager, the tool your AI uses to read your Spotify for Artists numbers, draft your pitches and manage your playlists. Paste this file into your AI chat after you download it: your AI checks the file, then follows the full guide inside, shows every change first, and asks before it writes anything.
---

# Spotify Manager 1.2.6: install

Spotify Manager is the tool your AI uses to read your Spotify for Artists numbers, draft your pitches and manage your playlists. It is not sold alone: it comes with the AI Music Label System and with the Ultra membership.

**This is the short page. The full guide is inside your download, in the file `spotify-manager-mcp/INSTALL.md`, next to the prompts for your AI (`START_PROMPT.md`). That is the one to follow: if it says this page has the same text, or a newer one, go on with the one in your download.**

## 1. What you need

- A computer with Python 3.10 or newer.
- Google Chrome, for your Spotify for Artists numbers.
- Your Vibedna licence key: it starts with `vbd_` and it is in your purchase email. With a membership, it is in the email that welcomed you to the plan.
- An AI app that can work with files on your computer, like Claude Code. It does the setup with you.

## 2. Download it

Open https://vibedna.ai/library, sign in with the email you bought with and tap Download on Spotify Manager. With the Vibedna connector, ask your AI for the download link of `spotify-manager`.

## 3. Check the file

The file is `spotify-manager-mcp-1.2.6.zip`. Its sha256 must be the one listed at https://vibedna.ai/installs/checksums.txt

```
Windows:  certutil -hashfile spotify-manager-mcp-1.2.6.zip SHA256
Mac:      shasum -a 256 spotify-manager-mcp-1.2.6.zip
Linux:    sha256sum spotify-manager-mcp-1.2.6.zip
```

If it is different, delete the file and download it again.

## 4. Set it up

Unzip it into a new folder, open your AI there and paste this:

```
Read spotify-manager-mcp/INSTALL.md in this folder and set up Spotify Manager with me, one step at a time. Show me each command before you run it and wait for my yes.
```

When it is installed, open `spotify-manager-mcp/START_PROMPT.md` and paste its first prompt.

Type your licence key and any other key yourself, in the place the guide points you to, never in the chat.

## 5. Help

Write to us from the chat on https://vibedna.ai and say it is about Spotify Manager. Never send a key.
