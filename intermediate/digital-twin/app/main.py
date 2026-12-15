import os, uuid
from pathlib import Path
from typing import Optional
import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel, Field

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini").strip()
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "").strip()
VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "").strip()
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
AVATAR = DATA / "avatar"
AUDIO = DATA / "audio"
AUDIO.mkdir(exist_ok=True)
app = FastAPI(title="Personal Digital Twin Starter", version="0.1.0")

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=6000)
class SpeakRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    voice_id: Optional[str] = None

@app.get("/", response_class=HTMLResponse)
def home():
    return HTMLResponse((ROOT / "app" / "index.html").read_text(encoding="utf-8"))

@app.get("/api/status")
def status() -> dict[str, bool | str]:
    result: dict[str, bool | str] = {
        "status": "ok",
        "openai_configured": bool(OPENAI_API_KEY),
        "elevenlabs_configured": bool(ELEVENLABS_API_KEY),
        "voice_id_configured": bool(VOICE_ID),
        "avatar_uploaded": AVATAR.exists(),
        "lip_sync": False,
    }
    return result

@app.get("/api/avatar")
def get_avatar():
    if not AVATAR.exists(): raise HTTPException(404, "No portrait uploaded")
    return FileResponse(AVATAR)

@app.post("/api/avatar")
async def upload_avatar(image: UploadFile = File(...)) -> dict[str, bool | int]:
    if image.content_type not in {"image/jpeg","image/png","image/webp"}:
        raise HTTPException(400, "Upload JPG, PNG, or WEBP")
    raw = await image.read()
    if len(raw) > 8*1024*1024: raise HTTPException(413, "Image must be under 8 MB")
    AVATAR.write_bytes(raw)
    return {"ok": True, "bytes": len(raw)}

@app.post("/api/chat")
async def chat(req: ChatRequest):
    if not OPENAI_API_KEY:
        raise HTTPException(503, "Set OPENAI_API_KEY in .env and restart the server")
    try:
        from openai import AsyncOpenAI
        client = AsyncOpenAI(api_key=OPENAI_API_KEY)
        result = await client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role":"system","content":"You are a helpful, natural conversational assistant for a personal digital-twin app. Do not claim to literally be the user or have their memories. Keep replies conversational."},
                {"role":"user","content":req.message}],
            temperature=0.7)
        return {"reply":result.choices[0].message.content or ""}
    except Exception as e:
        raise HTTPException(502, f"AI request failed: {type(e).__name__}: {e}")

@app.post("/api/voice/clone")
async def clone_voice(audio: UploadFile = File(...), name: str = Form(default="My Digital Twin Voice")) -> dict[str, Optional[str]]:
    if not ELEVENLABS_API_KEY:
        raise HTTPException(503, "Set ELEVENLABS_API_KEY in .env to enable voice cloning")
    raw = await audio.read()
    if len(raw) < 20000: raise HTTPException(400, "Sample is very small; try a clean 1–3 minute recording")
    if len(raw) > 25*1024*1024: raise HTTPException(413, "Audio must be under 25 MB")
    filename = Path(audio.filename or "voice_sample.wav").name
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            r = await client.post("https://api.elevenlabs.io/v1/voices/add",
                headers={"xi-api-key":ELEVENLABS_API_KEY},
                data={"name":name[:80], "description":"User-owned voice for personal digital twin"},
                files={"files":(filename,raw,audio.content_type or "audio/wav")})
        if r.status_code >= 400: raise HTTPException(r.status_code, "Voice provider rejected sample: " + r.text[:800])
        return {"voice_id":r.json().get("voice_id"),
                "message":"If the provider approves the clone, copy voice_id into ELEVENLABS_VOICE_ID in .env and restart."}
    except httpx.RequestError as e:
        raise HTTPException(502, f"Voice provider connection failed: {e}")

@app.post("/api/voice/speak")
async def speak(req: SpeakRequest):
    if not ELEVENLABS_API_KEY: raise HTTPException(503, "Set ELEVENLABS_API_KEY in .env")
    vid = (req.voice_id or VOICE_ID).strip()
    if not vid: raise HTTPException(400, "Create a voice clone and set ELEVENLABS_VOICE_ID in .env")
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            r = await client.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}",
                headers={"xi-api-key":ELEVENLABS_API_KEY,"Accept":"audio/mpeg","Content-Type":"application/json"},
                json={"text":req.text,"model_id":"eleven_multilingual_v2",
                      "voice_settings":{"stability":0.48,"similarity_boost":0.78}})
        if r.status_code >= 400: raise HTTPException(r.status_code, "TTS provider error: " + r.text[:800])
        filename = uuid.uuid4().hex + ".mp3"
        (AUDIO / filename).write_bytes(r.content)
        return {"audio_url":"/api/audio/" + filename}
    except httpx.RequestError as e:
        raise HTTPException(502, f"Voice provider connection failed: {e}")

@app.get("/api/audio/{filename}")
def get_audio(filename: str):
    p = AUDIO / Path(filename).name
    if not p.exists() or p.suffix != ".mp3": raise HTTPException(404, "Audio not found")
    return FileResponse(p, media_type="audio/mpeg")
