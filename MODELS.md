# Local model sizes + what ran on a 16 GB Mac

Download sizes from the ollama.com/library tag pages, checked **2026-12-07**. A model also needs memory for its context. On the 16 GB Mac at 64K context, `ollama ps` showed qwen3.5:4b at **4.1 GB**, 100% GPU, right after loading; during a pre-test task at 65,536 context it showed 5.5 GB.

| Model | Download | Tested in the video |
|---|---|---|
| qwen3.5:4b | 3.3–4.0 GB | **Yes**: Apple M2, 16 GB, 64K context |
| qwen3.5:9b | 6.6–7.6 GB | not tested |
| qwen3.5:27b | 17–20 GB | not tested |

## What we measured (Apple M2, 16 GB, qwen3.5:4b, 64K context)
| Step | Result |
|---|---|
| Plan agent, one small feature | 4m 48s, 11.8 tokens/s |
| Build agent, same feature | 4m 18s, 11.6 tokens/s |
| Result | Correct: Build fixed its own mistake, and the dry run reported the expected 18 files |
| Same model at the default 4K context | 8.8K tokens = 214% of the window; OpenCode compacted, then answered in 58.1 s |
| Same model, first pre-test | Wrote a `--summary` that never counted, and said it worked |

The table lists download sizes; runtime memory also depends on the context length. Only qwen3.5:4b was tested on this Mac.
