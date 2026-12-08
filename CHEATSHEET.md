# OpenCode + Ollama cheat sheet

Checked 2026-12-07 · OpenCode 2.4.5 · Ollama 0.40.21 · macOS (Apple M2, 16 GB).

## 1. Install Ollama
| OS | Command |
|---|---|
| macOS | `curl -fsSL https://ollama.com/install.sh \| sh` (or download the app from ollama.com) |
| Windows (PowerShell) | `irm https://ollama.com/install.ps1 \| iex` |

On macOS, Ollama needs macOS 14 Sonoma or later.

## 2. Install OpenCode 2.x
| Method | Command |
|---|---|
| Install script (macOS / Linux) | `curl -fsSL https://opencode.ai/v2/install \| bash` (note `/v2/`; open a new terminal afterwards) |
| Homebrew | `brew install anomalyco/tap/opencode-v2` |
| npm | `npm i -g @opencode/cli@latest` |

Check: `ollama --version` · `opencode --version`

## 3. Download a model
```sh
ollama pull qwen3.5:4b
ollama list
```
See [MODELS.md](MODELS.md) for download sizes and what ran on the 16 GB Mac.

## 4. Fix the context (do this before real work)
Below 24 GiB of VRAM, Ollama defaults to **4,096 tokens**. Ollama's docs say OpenCode needs **64,000+**.

| Where Ollama runs | How to set 64K |
|---|---|
| macOS app | `launchctl setenv OLLAMA_CONTEXT_LENGTH 64000`, then quit and reopen Ollama |
| Ollama app settings | Context length slider |
| `ollama serve` in a terminal | `OLLAMA_CONTEXT_LENGTH=64000 ollama serve` |

Check after the model has loaded once (for example `ollama run qwen3.5:4b "hi"`):
```sh
ollama ps        # CONTEXT should say 64000 (on the 16 GB M2: 100% GPU, 4.1 GB)
```

## 5. Start OpenCode with your local model
```sh
cd your-project
ollama launch opencode --model qwen3.5:4b
```
Ollama passes the model settings to OpenCode directly; it does not overwrite `~/.config/opencode/opencode.json` (Ollama docs).

## 6. Inside OpenCode
| Key | What it does |
|---|---|
| `shift+tab` | Switch agent: **Build** (edits files) ↔ **Plan** (its file-edit tool is blocked, but shell commands can still write files) |
| `ctrl+p` | Command list |
| `esc` | Interrupt the model |
| `ctrl+c` | Exit |

Bottom right of the screen: tokens used and % of the context window. In the video, 214% meant OpenCode had to compact the conversation.

## 7. Ask before shell commands
OpenCode 2.x allows shell commands in every agent by default, **including Plan** (opencode.ai/docs/permissions). To be asked first, put this in `opencode.jsonc` in your project:
```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    { "action": "shell", "resource": "*", "effect": "ask" }
  ]
}
```
OpenCode then shows: Allow once / Always allow / Reject.

## 8. Check the agent's work
```sh
git diff --stat
python3 tidy.py messy --dry-run --summary
```
Small local models can claim success when the code is wrong. Read the diff and run it yourself.

## Sources
docs.ollama.com/integrations/opencode · docs.ollama.com/context-length · docs.ollama.com/faq · opencode.ai/docs/permissions · opencode.ai/docs/agents · github.com/anomalyco/opencode · github.com/ollama/ollama (all checked 2026-12-07)
