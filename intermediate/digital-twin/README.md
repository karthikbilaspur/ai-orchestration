# Personal Digital Twin — starter

A runnable browser app with portrait upload, typed chat, browser microphone transcription where supported, AI replies, optional voice cloning, and speech output.

 What works / limitations

- Implemented: FastAPI app, browser UI, portrait upload, chat endpoint, voice-sample upload endpoint, text-to-speech endpoint.
- Requires keys and provider access: AI responses (OpenAI), voice cloning/TTS (ElevenLabs).
- Not included: live animated facial expressions or lip-sync. The portrait remains still. A streaming-avatar service or a locally deployed animation model is required for that.

 Voice sample
Start with 1–3 minutes of clean speech in a quiet room. One speaker only, no music or echo, natural speaking voice, varied sentences, no clipping. WAV or MP3 is fine; WAV 44.1 kHz mono is a safe recording target. Use only your own voice or a voice you have explicit permission to clone. Provider requirements and approval vary.

 Run
Python 3.10+:

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
# add keys to .env, then:
uvicorn app.main:app --reload

```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). API docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

No API keys? The app still starts, but chat/voice provider endpoints report setup errors. This prototype is for local use; add authentication, upload limits, rate limits, and secret management before exposing it publicly. Provider usage may incur charges.
