# voice.py - Jarvis Pro Voice Handler
# ====================================
# Handles speech recognition and text-to-speech functionality

import speech_recognition as sr
import pyttsx3
import logging
from config import (
    WAKE_WORD, SPEECH_RECOGNITION_TIMEOUT, SPEECH_RATE,
    SPEECH_VOLUME, LANGUAGE, LOG_FILE, DEBUG_MODE
)

logging.basicConfig(filename=LOG_FILE, level=logging.INFO)
logger = logging.getLogger(__name__)

class VoiceHandler:
    """Manages voice input/output for Jarvis Pro"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self._configure_tts()
        if DEBUG_MODE:
            logger.info("VoiceHandler initialized")
    
    def _configure_tts(self):
        """Configure text-to-speech engine"""
        self.engine.setProperty('rate', SPEECH_RATE)
        self.engine.setProperty('volume', SPEECH_VOLUME)
        # Use default voice (can be customized)
        voices = self.engine.getProperty('voices')
        if voices:
            self.engine.setProperty('voice', voices[0].id)
    
    def listen_for_wake_word(self):
        """
        Listen continuously for wake word.
        Returns True when wake word is detected, False on error.
        """
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                print(f"🎤 Listening for wake word: '{WAKE_WORD.upper()}'...")
                audio = self.recognizer.listen(
                    source,
                    timeout=SPEECH_RECOGNITION_TIMEOUT,
                    phrase_time_limit=10
                )
                
                text = self.recognizer.recognize_google(audio, language=LANGUAGE).lower()
                logger.info(f"Heard: {text}")
                print(f"You said: {text}")
                
                if WAKE_WORD in text:
                    return True
                return False
        
        except sr.UnknownValueError:
            if DEBUG_MODE:
                print("Could not understand audio. Please try again.")
            return False
        except sr.RequestError as e:
            logger.error(f"Speech recognition error: {e}")
            print(f"Speech recognition error: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error in listen_for_wake_word: {e}")
            return False
    
    def listen_for_command(self):
        """
        Listen for a voice command after wake word is detected.
        Returns the recognized text or None if failed.
        """
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                print("🎤 Listening for command...")
                audio = self.recognizer.listen(
                    source,
                    timeout=SPEECH_RECOGNITION_TIMEOUT,
                    phrase_time_limit=None
                )
                
                text = self.recognizer.recognize_google(audio, language=LANGUAGE).lower()
                logger.info(f"Command heard: {text}")
                print(f"You said: {text}")
                
                return text
        
        except sr.UnknownValueError:
            print("Could not understand the command. Please try again.")
            return None
        except sr.RequestError as e:
            logger.error(f"Speech recognition error: {e}")
            print(f"Speech recognition error: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error in listen_for_command: {e}")
            return None
    
    def speak(self, text):
        """
        Convert text to speech and play it.
        
        Args:
            text (str): Text to speak
        """
        try:
            print(f"🔊 Speaking: {text}")
            logger.info(f"TTS output: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            logger.error(f"TTS error: {e}")
            print(f"Text-to-speech error: {e}")
    
    def speak_async(self, text):
        """
        Speak text without blocking (runs in background).
        
        Args:
            text (str): Text to speak
        """
        try:
            self.engine.say(text)
            # Run without blocking
            self.engine.startLoop(repeat=False)
        except Exception as e:
            logger.error(f"Async TTS error: {e}")
    
    def stop_listening(self):
        """Stop the recognizer and TTS engine"""
        try:
            self.engine.stop()
            logger.info("Voice handler stopped")
        except Exception as e:
            logger.error(f"Error stopping voice handler: {e}")
