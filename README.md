# OpenCode + Ollama setup: free local AI coding (Shipped Tonight)

Companion repo for the video **OpenCode + Ollama: Free Local AI Coding on a 16GB Mac** on [Shipped Tonight](https://www.youtube.com/@shippedtonight) (video link added when it goes live)

Recorded and tested on **2026-12-07** with OpenCode 2.4.5 and Ollama 0.40.21 on an Apple M2 Mac with 16 GB of memory (macOS). Windows lines are from the official docs, not tested here.

- [`CHEATSHEET.md`](CHEATSHEET.md): the commands from the video, plus the official Windows install line for Ollama.
- [`MODELS.md`](MODELS.md): model download sizes (from ollama.com/library) and what actually ran on the 16 GB Mac.
- [`opencode.jsonc`](opencode.jsonc): the rule from the video that makes OpenCode **ask before shell commands** (Allow once / Always allow / Reject). Put it in your project folder, as in the video.
- [`opencode.ollama.json`](opencode.ollama.json): optional manual provider config in the format from Ollama's OpenCode docs (`@ai-sdk/openai-compatible`, `http://localhost:11434/v1`). OpenCode 2.4.5 lists `ollama/qwen3.5:4b` with it; the video doesn't use it. You don't need it if you start OpenCode with `ollama launch opencode`.
- [`demo/`](demo/): the exact project from the video, after the local model added `--summary`.

## Quick start (macOS 14 or later)

```sh
curl -fsSL https://ollama.com/install.sh | sh          # Ollama
curl -fsSL https://opencode.ai/v2/install | bash        # OpenCode 2.x (open a new terminal after)
ollama pull qwen3.5:4b                                  # ~4 GB model
launchctl setenv OLLAMA_CONTEXT_LENGTH 64000            # then quit and reopen the Ollama app
cd your-project
ollama launch opencode --model qwen3.5:4b
```

**The 4K trap:** below 24 GiB of VRAM, Ollama's default context is 4,096 tokens. Ollama's docs say OpenCode needs at least 64,000. On the 16 GB Mac, the default made OpenCode compact the conversation (214% of the window) before it could answer. Check with `ollama ps` (CONTEXT column).

## Try the demo (Python 3.9 or later, nothing to install)

```sh
cd demo
python3 tidy.py messy --dry-run --summary   # preview + counts per folder, moves nothing
```

Counts from the recording: archives 2, audio 2, documents 6, images 5, other 1, video 2 (18 files). The files in `messy/` are one-line text placeholders.

## Who wrote what

- `demo/tidy.py`, `AGENTS.md` and `README.md` were written by Codex CLI in [video 003](https://youtu.be/NrewKbg6zT0).
- The `--summary` feature (`git diff`: 1 file, 15 lines added, 2 removed) was written on camera in this video by **qwen3.5:4b running locally in OpenCode**, in Plan then Build mode. It is kept exactly as the model wrote it.
- Claude only orchestrated, reviewed and tested. MIT licensed.
