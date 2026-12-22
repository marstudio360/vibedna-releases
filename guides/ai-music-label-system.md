---
name: ai-music-label-system
description: Install AI Music Label System, everything your AI needs to take one finished track to a release, with its cover and its video. Paste this file into your AI chat after you download it: your AI checks the file, then follows the full guide inside, shows every change first, and asks before it writes anything.
---

# AI Music Label System 1.2.3: install

AI Music Label System is everything your AI needs to take one finished track to a release, with its cover and its video.

**This is the short page. The full guide is inside your download, in the file `START-HERE.md`, with `WORKFLOW.md` and the journal next to it. That is the one to follow: if it says this page has the same text, or a newer one, go on with the one in your download.**

## 1. What you need

- A computer with Python 3.10 or newer.
- Your Vibedna licence keys: they start with `vbd_`, one for each tool, and they are in your purchase email. With a membership, your one key is in the email that welcomed you to the plan.
- Your own account with a music distributor.
- An AI app that can work with files on your computer, like Claude Code. It does the setup with you.

## 2. Download it

Open https://vibedna.ai/library, sign in with the email you bought with and tap Download on AI Music Label System. With the Vibedna connector, ask your AI for the download link of `music-system`.

## 3. Check the file

The file is `AI-Music-Label-System-1.2.3.zip`. Its sha256 must be the one listed at https://vibedna.ai/installs/checksums.txt

```
Windows:  certutil -hashfile AI-Music-Label-System-1.2.3.zip SHA256
Mac:      shasum -a 256 AI-Music-Label-System-1.2.3.zip
Linux:    sha256sum AI-Music-Label-System-1.2.3.zip
```

If it is different, delete the file and download it again.

## 4. Set it up

Unzip it into a new folder, open your AI there and paste this:

```
Read START-HERE.md in this folder and set up AI Music Label System with me, one step at a time. Show me each command before you run it and wait for my yes.
```

Cover Studio, Viz Studio and Spotify Manager are three more downloads in your library, each with its own `INSTALL.md`. `START-HERE.md` tells your AI in which order to set them up.

Type your licence key and any other key yourself, in the place the guide points you to, never in the chat.

## 5. Help

Write to us from the chat on https://vibedna.ai and say it is about AI Music Label System. Never send a key.
