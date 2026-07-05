import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
import queue
import threading

from src.multilang_commands import MultiLangCommands


class WhisperVoiceController:

    def __init__(self, callback):

        self.callback = callback
        self.multilang = MultiLangCommands()
        self.q = queue.Queue()

        # Load Whisper model
        self.model = WhisperModel("base", compute_type="int8")

        self.sample_rate = 16000
        self.running = True

    def audio_callback(self, indata, frames, time, status):
        self.q.put(indata.copy())

    def start(self):

        def process_audio():

            audio_buffer = []

            with sd.InputStream(
                samplerate=self.sample_rate,
                channels=1,
                callback=self.audio_callback
            ):

                while self.running:

                    try:
                        data = self.q.get(timeout=1)
                        audio_buffer.append(data)

                        # ❗ Safety check
                        if len(audio_buffer) == 0:
                            continue

                        # Convert to numpy array
                        audio = np.concatenate(audio_buffer, axis=0).flatten()

                        # Process every 3 seconds
                        if len(audio) > self.sample_rate * 3:

                            segments, _ = self.model.transcribe(
                                audio,
                                language="en"
                            )

                            text = " ".join([seg.text for seg in segments]).lower()

                            print("Whisper Raw:", text)

                            # Convert to clean command
                            command = self.multilang.normalize(text)

                            if command:
                                self.callback(command)

                            # reset buffer
                            audio_buffer = []

                    except Exception:
                        pass

        thread = threading.Thread(target=process_audio, daemon=True)
        thread.start()