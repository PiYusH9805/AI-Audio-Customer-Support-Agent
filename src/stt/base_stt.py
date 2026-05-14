import whisper
import tempfile
import os


class STTService:

    def __init__(self, config):
        self.config = config
        self.client = None
        self.is_initialized = False

    async def initialize(self):

        model_name = self.config.get("model", "base")

        self.client = whisper.load_model(model_name)

        self.is_initialized = True

    async def transcribe(self, audio_bytes: bytes):

        temp_audio_path = None

        try:
            with tempfile.NamedTemporaryFile(
                    suffix=".wav",
                    delete=False
            ) as temp_file:
                temp_audio_path = temp_file.name
    
                temp_file.write(audio_bytes)
                temp_file.flush()
    
            result = self.client.transcribe(
                temp_audio_path
            )
    
            return result["text"]

        finally:
            if temp_audio_path and os.path.exists(temp_audio_path):
                os.remove(temp_audio_path)
