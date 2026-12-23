# Vibedna releases: the public record

This repository is the public record of the tools Vibedna publishes at https://vibedna.ai. It exists so that you, or the AI
that installs a tool for you, can check a download against a second place that is not the page you got it from.

What is here:

- `checksums.txt`: the SHA-256 of every current download, one per line (`<sha256>  <file name>`).
- `manifests/<file name>.sha256`: the SHA-256 of every file inside that zip, so you can check the unzipped folder too.
- `guides/`: the install page of each tool, the same text that is served at `https://vibedna.ai/installs/<tool>.md`. For the paid tools it is one page: the full guide is inside the download.
- `source/<tool>/`: the full code of the tools that are free in the store, exactly as it is inside the zip.

Every change is a commit, so the history shows when a checksum was published and that it was not changed afterwards.

## How to check a download

1. Get the file from your library at https://vibedna.ai/library.
2. Compute its SHA-256. Linux: `sha256sum <file>`. macOS: `shasum -a 256 <file>`. Windows PowerShell: `Get-FileHash <file>`.
3. Find the file name in `checksums.txt`. The two values must be equal. If they differ, do not install it and write to admin@vibedna.ai.
4. After unzipping you can check each file against `manifests/<file name>.sha256` the same way.

## What this does and does not prove

It proves that the file you have is the file we published, and that we did not swap it later without a visible commit.
It does not prove that the code is safe: for the free tools you can read the code here before you install anything; for the
paid tools, read the code in your own copy first, which is what each install guide asks your AI to do.

## Current downloads

| Tool | File | Bytes | Files | Source here |
|---|---|---|---|---|
| ads-system | `ads-system-2.0.1.zip` | 589,797 | 99 | no (paid tool): checksums and file list only |
| ai-company-system | `ai-company-system-1.1.1.zip` | 400,568 | 109 | no (paid tool): checksums and file list only |
| ai-music-label-system | `AI-Music-Label-System-1.2.3.zip` | 147,748 | 4 | no (paid tool): checksums and file list only |
| content-studio | `social-content-studio-mcp-1.3.11.zip` | 108,254 | 11 | yes, in `source/content-studio/` |
| control-dna | `control-dna-4.1.1.zip` | 483,334 | 58 | no (paid tool): checksums and file list only |
| cover-studio | `cover-studio-mcp-1.1.7.zip` | 77,744 | 14 | no (paid tool): checksums and file list only |
| ebook-forge | `ebook-forge-mcp-1.2.6.zip` | 231,999 | 62 | no (paid tool): checksums and file list only |
| ebook-system | `Ebook-System-1.2.8.zip` | 257,146 | 64 | no (paid tool): checksums and file list only |
| email-dna | `email-dna-2.3.0.zip` | 166,067 | 40 | no (paid tool): checksums and file list only |
| game-assets | `game-assets-mcp-1.0.6.zip` | 61,803 | 15 | yes, in `source/game-assets/` |
| godot | `godot-vibe-mcp-1.1.8.zip` | 70,350 | 7 | no (paid tool): checksums and file list only |
| google-ads | `google-ads-dna-1.0.8.zip` | 27,204 | 6 | no (paid tool): checksums and file list only |
| gumroad | `gumroad-dna-2.3.4.zip` | 27,701 | 12 | yes, in `source/gumroad/` |
| jester | `jester-mcp-1.0.10.zip` | 168,410 | 51 | no: checksums and file list only |
| measure-dna | `measure-dna-1.2.3.zip` | 42,089 | 6 | no (paid tool): checksums and file list only |
| post-engine | `post-engine-1.0.2.zip` | 13,749 | 4 | no (paid tool): checksums and file list only |
| social-brain | `social-brain-mcp-1.12.20.zip` | 642,255 | 37 | no (paid tool): checksums and file list only |
| spotify-manager | `spotify-manager-mcp-1.2.6.zip` | 57,871 | 11 | no (paid tool): checksums and file list only |
| store-system | `store-system-1.2.3.zip` | 1,346,912 | 279 | no (paid tool): checksums and file list only |
| unity | `unity-vibe-mcp-1.0.4.zip` | 38,763 | 5 | no (paid tool): checksums and file list only |
| unreal | `unreal-vibe-mcp-1.0.4.zip` | 29,708 | 5 | no (paid tool): checksums and file list only |
| vault | `vault-mcp-1.1.7.zip` | 30,149 | 10 | yes, in `source/vault/` |
| vibegen | `vibegen-mcp-1.1.3.zip` | 18,389 | 5 | yes, in `source/vibegen/` |
| viral-radar | `viral-radar-1.0.2.zip` | 67,479 | 18 | no (paid tool): checksums and file list only |
| viz-studio | `viz-studio-mcp-1.1.6.zip` | 41,615 | 8 | no (paid tool): checksums and file list only |
| youtubedna | `youtubedna-mcp-1.0.9.zip` | 35,391 | 6 | no (paid tool): checksums and file list only |

Support: admin@vibedna.ai
