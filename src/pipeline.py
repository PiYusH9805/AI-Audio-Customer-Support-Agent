import time

from src.stt.base_stt import STTService
from src.tts.base_tts import TTSService
from src.llm.agent import CustomerSupportAgent


class AudioPipeline:

    def __init__(
            self,
            stt_config,
            llm_config,
            tts_config
    ):

        self.stt_config = stt_config
        self.llm_config = llm_config
        self.tts_config = tts_config

    async def initialize(self):

        self.stt = STTService(
            self.stt_config
        )

        await self.stt.initialize()

        self.llm_agent = CustomerSupportAgent(
            self.llm_config
        )

        await self.llm_agent.initialize()

        self.tts = TTSService(
            self.tts_config
        )

        await self.tts.initialize()

    async def process_audio_with_transcript(
            self,
            audio_bytes: bytes
    ):

        start_time = time.time()

        # STT
        user_input = await self.stt.transcribe(
            audio_bytes
        )

        # LLM
        agent_response = await self.llm_agent.process_query(
            user_input
        )

        # TTS
        response_audio = await self.tts.synthesize(
            agent_response
        )

        processing_time = int(
            (time.time() - start_time) * 1000
        )

        transcript = {
            "user_input": user_input,
            "agent_response": agent_response
        }

        return (
            response_audio,
            transcript,
            processing_time
        )