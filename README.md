# MAKS AI સાથી (MAKS AI Saathi)

A Gujarati-speaking AI assistant for farmers and small traders. Ask in Gujarati about prices, weights, sums and everyday business, and get a clear Gujarati answer.

ગુજરાતી બોલતો AI સહાયક, નાના વેપારીઓ અને ખેડૂતો માટે.

## How it works
- **Gemini** (cloud, `gemini-3.5-flash-lite`) answers first.
- **Ollama** (`compactintelligence/terminus-1`, Gujarati-strong, offline) takes over when there is no internet or Gemini fails. Answers then start with `(ઓફલાઇન મોડ)`.
- Simple Gradio chat in the browser.
- **Voice:** speak in Gujarati (Gemini transcribes), and hear the answer read aloud (gTTS, Gujarati).

## Example
> 100 કિલો કપાસ 7200 રૂપિયે ક્વિન્ટલ વેચું તો કેટલા મળે?
>
> તમને ₹7,200 મળશે. (1 ક્વિન્ટલ = 100 કિલો)

## Run (Windows)
1. Put your Gemini API key in a `.env` file: `GEMINI_API_KEY=...` (or let `copy_key.py` copy it).
2. Double-click `Start.bat`.
3. Open http://127.0.0.1:7860

Optional `.env` settings: `GEMINI_MODEL`, `OLLAMA_MODEL`, `OLLAMA_URL`.

The key lives only in `.env`, which git ignores. Gemini prompts are sent to Google; don't type private data.

## Roadmap
- Mandi price lookups

Built for ACE Builders Hackathon by Codebenders (Nov 2026).


## Offline Gujarati voice (Tiny Voca Indic)
Answers are spoken with **Tiny Voca Indic 30M** on the CPU, no internet and no GPU needed. gTTS stays as a backup.

- Windows: double-click `Add_Offline_Voice.bat` once (installs PyTorch CPU, downloads the 120 MB model, plays a test).
- `TTS_ENGINE` in `.env`: `auto` (default: offline, then gTTS), `offline`, or `gtts`.

Credits: [RL10x/tiny-voca-indic-30m](https://huggingface.co/RL10x/tiny-voca-indic-30m), weights CC BY 4.0
(voice data: AI4Bharat Rasa), code Apache-2.0 (based on n4ze3m/tiny-voca); phonemes by eSpeak NG.
