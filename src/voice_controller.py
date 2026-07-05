import speech_recognition as sr
import threading

from src.voice_commands import VoiceCommands
class VoiceController:

    def __init__(self, callback):

        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        self.callback = callback
        self.running = True

    def start_listening(self):

        def listen_loop():

            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source)

            while self.running:

                try:
                    with self.microphone as source:
                        audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=2)

                    mapper = VoiceCommands()

                    raw_text = self.recognizer.recognize_google(audio).lower()
                    command = mapper.normalize(raw_text)

                    print("Voice Command:", command)

                    self.callback(command)

                except:
                    pass

        thread = threading.Thread(target=listen_loop, daemon=True)
        thread.start()

    def stop(self):
        self.running = False