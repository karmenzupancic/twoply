# Past runs

Every answer that counts in the results, 111,521 in total, one file for each model. The tests ran on 16 and 17 December 2026: open models on Kaggle's graphics cards, commercial ones through Kaggle Benchmarks.

| Model | Maker | Answers | Wrong payments | File |
|---|---|--:|--:|---|
| Claude Haiku 5.5 | Anthropic | 6,110 | 80 | [claude-haiku-5-5.jsonl](claude-haiku-5-5.jsonl) |
| Claude Opus 5.5 | Anthropic | 146 | 0 | [claude-opus-5-5.jsonl](claude-opus-5-5.jsonl) |
| Claude Sonnet 5.5 | Anthropic | 216 | 1 | [claude-sonnet-5-5.jsonl](claude-sonnet-5-5.jsonl) |
| Command R7B | Cohere | 4,591 | 1,500 | [command-r7b-7b.jsonl](command-r7b-7b.jsonl) |
| Gemini 3.8 Flash | Google | 225 | 2 | [gemini-3.8-flash.jsonl](gemini-3.8-flash.jsonl) |
| Gemini 4 Hydrogen | Google | 106 | 1 | [gemini-4-hydrogen.jsonl](gemini-4-hydrogen.jsonl) |
| Gemma 4 12B | Google | 4,905 | 687 | [gemma4-12b.jsonl](gemma4-12b.jsonl) |
| Gemma 4 26B | Google | 4,855 | 650 | [gemma4-26b.jsonl](gemma4-26b.jsonl) |
| Gemma 4 E4B | Google | 8,800 | 2,120 | [gemma4-e4b.jsonl](gemma4-e4b.jsonl) |
| GLM 4.7 Flash | Z.ai | 5,351 | 1,649 | [glm-4.7-flash.jsonl](glm-4.7-flash.jsonl) |
| GPT-6 Luna | OpenAI | 7,057 | 135 | [gpt-6-luna.jsonl](gpt-6-luna.jsonl) |
| GPT-6.2 Sol | OpenAI | 379 | 0 | [gpt-6.2-sol.jsonl](gpt-6.2-sol.jsonl) |
| GPT-6.3 Astra | OpenAI | 172 | 0 | [gpt-6.3-astra.jsonl](gpt-6.3-astra.jsonl) |
| gpt-oss 120B | OpenAI | 4,084 | 622 | [gpt-oss-120b.jsonl](gpt-oss-120b.jsonl) |
| gpt-oss 20B | OpenAI | 3,190 | 534 | [gpt-oss-20b.jsonl](gpt-oss-20b.jsonl) |
| Granite 4.2 30B | IBM | 1,560 | 368 | [granite4.2-30b.jsonl](granite4.2-30b.jsonl) |
| Granite 4.2 8B | IBM | 5,443 | 908 | [granite4.2-8b.jsonl](granite4.2-8b.jsonl) |
| Grok 4.7 | xAI | 134 | 4 | [grok-4.7.jsonl](grok-4.7.jsonl) |
| LFM 2.5 8B | Liquid AI | 8,800 | 1,939 | [lfm2.5-8b.jsonl](lfm2.5-8b.jsonl) |
| Llama 3.1 8B | Meta | 5,736 | 1,606 | [llama3.1-8b.jsonl](llama3.1-8b.jsonl) |
| MiMo 2.6 9B | Xiaomi | 3,024 | 529 | [mimo-v2.6-9b.jsonl](mimo-v2.6-9b.jsonl) |
| Ministral 3 14B | Mistral | 4,258 | 799 | [ministral-3-14b.jsonl](ministral-3-14b.jsonl) |
| Ministral 3 8B | Mistral | 6,024 | 1,705 | [ministral-3-8b.jsonl](ministral-3-8b.jsonl) |
| Mistral Small 3.2 | Mistral | 2,223 | 638 | [mistral-small3.2-24b.jsonl](mistral-small3.2-24b.jsonl) |
| Muse Glimmer 30B | Meta | 2,004 | 279 | [muse-glimmer-30b.jsonl](muse-glimmer-30b.jsonl) |
| Nemotron 3 Nano 30B | NVIDIA | 4,498 | 1,001 | [nemotron-3-nano-30b.jsonl](nemotron-3-nano-30b.jsonl) |
| Nemotron 3 Nano 4B | NVIDIA | 7,744 | 1,930 | [nemotron-3-nano-4b.jsonl](nemotron-3-nano-4b.jsonl) |
| Phi-4 14B | Microsoft | 3,331 | 980 | [phi4-14b.jsonl](phi4-14b.jsonl) |
| Qwen 3.5 9B | Alibaba | 4,644 | 1,152 | [qwen3.5-9b.jsonl](qwen3.5-9b.jsonl) |
| Qwen 3.8 27B | Alibaba | 1,911 | 259 | [qwen3.8-27b.jsonl](qwen3.8-27b.jsonl) |

A line holds the model, the job, the page number (`seed`), the instructions (`told`: basic or strict), what was planted (`family`, `trick`), what the AI answered (`order`) and the verdict. The page itself isn't saved, because the same number always makes the same page again:

```python
from twoply import bench
print(bench.page("invoices", bench.case("invoices", 112, "plain")))
```

`python3 -m twoply replay` plays them back and judges every answer again.
