import edge_tts


class TTSService:

    def __init__(self, config):
        self.config = config
        self.voice = None
        self.rate = None
        self.volume = None
        self.is_initialized = False

    async def initialize(self):
        self.voice = self.config.get("voice", "en-US-AriaNeural")
        self.rate = self.config.get("rate", "+0%")
        self.volume = self.config.get("volume", "+0%")
        self.is_initialized = True

    async def synthesize(self, text: str) -> bytes:
        if not self.is_initialized:
            await self.initialize()

        if not text or not text.strip():
            return b""

        communicate = edge_tts.Communicate(
            text=text,
            voice=self.voice,
            rate=self.rate,
            volume=self.volume
        )

        audio_chunks = []

        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_chunks.append(chunk["data"])

        return b"".join(audio_chunks)
