from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse
import io
import base64

from src.pipeline import AudioPipeline

app = FastAPI()

pipeline = None


@app.on_event("startup")
async def startup_event():

    global pipeline

    stt_config = {
        "model": "base"
    }

    llm_config = {
        "model": "llama-3.3-70b-versatile"
    }

    tts_config = {
        "voice": "en-US-AriaNeural"
    }

    pipeline = AudioPipeline(
        stt_config,
        llm_config,
        tts_config
    )

    await pipeline.initialize()


@app.get("/")
async def root():

    return {
        "message": "Audio Support Agent Running"
    }


@app.get("/health")
async def health():

    return {
        "status": "healthy"
    }


@app.post("/chat/text")
async def text_chat(data: dict):

    query = data["text"]

    response = await pipeline.llm_agent.process_query(
        query
    )

    return {
        "response": response
    }


@app.post("/chat/audio")
async def audio_chat(
        audio: UploadFile = File(...)
):

    audio_bytes = await audio.read()

    response_audio, transcript, processing_time = (
        await pipeline.process_audio_with_transcript(
            audio_bytes
        )
    )

    audio_base64 = base64.b64encode(
        response_audio
    ).decode("utf-8")

    return {
        "success": True,
        "audio_response": audio_base64,
        "transcript": transcript,
        "processing_time_ms": processing_time
    }