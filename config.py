# Jarvis Pro Configuration
# ========================

# OpenAI API Configuration
OPENAI_API_KEY = "your_openai_api_key_here"
OPENAI_MODEL = "gpt-4-turbo-preview"

# Voice Configuration
WAKE_WORD = "jarvis"
SPEECH_RECOGNITION_TIMEOUT = 10  # seconds
SPEECH_RECOGNITION_PHRASE_TIME_LIMIT = None
LANGUAGE = "en-US"

# Audio Configuration
MICROPHONE_INDEX = None  # None = default microphone
SPEECH_RATE = 150  # Words per minute for TTS
SPEECH_VOLUME = 0.9  # 0.0 to 1.0

# System Automation
AUTO_OPEN_APPS = {
    "chrome": "start chrome",
    "notepad": "start notepad",
    "calculator": "start calc",
    "task manager": "taskmgr",
    "settings": "ms-settings:",
}

# Flex Mode
FLEX_MODE_ENABLED = True
FLEX_MODE_DEMO_COMMANDS = [
    "Open chrome",
    "Type Jarvis Pro is amazing",
    "Open notepad",
    "Type System automation in action"
]

# Logging
LOG_FILE = "jarvis_pro.log"
DEBUG_MODE = True

# Application Settings
LISTEN_ON_STARTUP = False
AUTO_RESPOND = True
MAX_RETRY_ATTEMPTS = 3
