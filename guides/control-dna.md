---
name: control-dna-install
description: Install Control Room DNA, the one app to see and run every business you have: sales, ads, profit, customers and your AI team. It runs on your own computer or server and opens on your phone and PC. Paste this file into your AI chat after you download it: your AI checks the file, then follows the full guide inside, shows every change first, and asks before it writes anything.
---

# Control Room DNA 4.1.3: install

The full guide is inside your download, in the file `INSTALL.md`, next to the prompts for your AI (`START_PROMPT.md`). This page gets you there.

## 1. What you need

- A computer or server that stays on while you use the app, with Python 3.10 or newer.
- Your Vibedna licence key: it starts with `vbd_` and it is in your purchase email and in your library, https://vibedna.ai/library
- An AI app that can work with files on your computer, like Claude Code. It does the setup with you.
- Only if you want them: Stripe for your sales, a Meta ad account for your ads.

You use the app on your phone too: you open its address and add it to your home screen. The setup shows you how.

## 2. Download it

Open https://vibedna.ai/library, sign in with the email you bought with and tap Download on Control Room DNA. With the Vibedna connector, ask your AI for the download link of `control-dna`.

## 3. Check the file

The file is `control-dna-4.1.3.zip`. Its sha256 must be the one listed at https://vibedna.ai/installs/checksums.txt

```
Windows:  certutil -hashfile control-dna-4.1.3.zip SHA256
Mac:      shasum -a 256 control-dna-4.1.3.zip
Linux:    sha256sum control-dna-4.1.3.zip
```

If it is different, delete the file and download it again.

## 4. Set it up

Unzip it, open `START_PROMPT.md` and paste the first prompt into your AI. It reads `INSTALL.md`, sets the app up with you one step at a time and shows it first with sample businesses.

Type your licence key, your PIN and any other key yourself, in the file your AI points you to, never in the chat.

## 5. Help

Write to us from the chat on https://vibedna.ai and say it is about Control Room DNA. Never send a key.
