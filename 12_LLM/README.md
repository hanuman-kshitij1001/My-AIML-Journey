# 12_LLM

My LLM learning workspace. I am studying how LLMs work (theory and from-scratch code) and how to build applications on top of them.

## Plan

| Phase | Topic | Status |
|---|---|---|
| 1 | LLM fundamentals: what an LLM is, tokenization, embeddings, attention, transformers, training, inference, sampling | Not started |
| 2 | Build a small GPT from scratch in PyTorch (character level first) | Not started |
| 3 | LLM applications: first API calls, streaming, structured outputs, tool calling, async and retries, cost tracking | Not started |
| 4 | Capstone: a streaming, tool-using assistant with a FastAPI backend | Not started |
| 5 | RAG ("chat with your PDF"), embeddings, vector database, evaluation | Not started |

## Learning sources

- Vizuara, "Building LLMs from scratch" (YouTube playlist, 43 videos when I checked): https://www.youtube.com/playlist?list=PLPTV0NXA_ZSgsLAr8YCgCwhPIJNNtexWu
- An LLM engineering course with modules M1 (concepts) and M2 (building applications).

## Conventions

- One folder per topic, numbered in the order I study it, for example `01_Tokenization`, `02_Embeddings`.
- Each topic folder has `Notes.md` (what I understood, in my own words) and a notebook or script with my own code.
- API keys come from environment variables listed in the root `.env.example`. A real `.env` is never committed.
- Mini GPT and the capstone will live in their own folders or repositories with their own README.
