# 🤖 JARVIS PRO - AI Voice Assistant
**Advanced Windows-based AI Assistant with Voice Control & System Automation**

---

## Overview

Jarvis Pro is an intelligent AI-powered voice assistant designed for Windows that combines speech recognition, AI decision-making (powered by OpenAI), and system automation. Control your PC with natural voice commands, automate tasks, and experience seamless Windows integration.

**Key Features:**
- 🎤 Voice command recognition with "Jarvis" wake word
- 🧠 AI-powered command interpretation using GPT-4
- ⚙️ Windows system automation (open apps, type, click, etc.)
- 💬 Natural language responses with text-to-speech
- ⚡ Flex Mode for demonstration of automation capabilities
- 📊 Detailed logging and debug mode
- 🔧 Modular architecture for easy customization

---

## System Requirements

- **OS:** Windows 10 or higher
- **Python:** 3.10 or higher
- **RAM:** 4GB minimum (8GB recommended)
- **Microphone:** Required for voice input
- **Internet:** Required for OpenAI API calls

---

## Installation

### Step 1: Install Python 3.10+
Download from [python.org](https://www.python.org/downloads/) and ensure you check "Add Python to PATH" during installation.

### Step 2: Clone or Download Jarvis Pro
```bash
# Create a directory for Jarvis Pro
mkdir JarvisPro
cd JarvisPro

# Copy all files (main.py, brain.py, voice.py, actions.py, config.py, requirements.txt)
# into this directory
```

### Step 3: Install Dependencies
```bash
# Install required Python packages
pip install -r requirements.txt

# Note: If you encounter issues with pyaudio on Windows, you may need to:
# pip install pipwin
# pipwin install pyaudio
```

### Step 4: Configure OpenAI API Key
1. Get your OpenAI API key from [platform.openai.com](https://platform.openai.com/api-keys)
2. Open `config.py` and replace the placeholder:
```python
OPENAI_API_KEY = "your_actual_api_key_here"
```

### Step 5: Run Jarvis Pro
```bash
python main.py
```

---

## Usage

### Basic Commands

Once Jarvis Pro is running:

1. **Say the wake word:** "Jarvis"
2. **Give a command:**
   - "Open chrome"
   - "Open notepad"
   - "Type hello world"
   - "What time is it?"

3. **Flex Mode:** Say "flex" or "show mode" to see automation in action

### Voice Command Examples

```
"Jarvis open calculator"          → Opens Windows Calculator
"Jarvis open notepad"             → Opens Notepad
"Jarvis type hello"               → Types "hello"
"Jarvis show mode"                → Starts Flex Mode demo
"Jarvis what is the weather"      → AI responds with conversation
```

### Special Commands

- **Type `flex`** in the terminal to start Flex Mode manually
- **Type `quit`** or **Ctrl+C** to exit Jarvis Pro
- **Press Ctrl+C** to stop current operation

---

## Project Structure

```
JarvisPro/
├── main.py                 # Main application and orchestration
├── brain.py               # AI decision-making engine (OpenAI)
├── voice.py               # Speech recognition & text-to-speech
├── actions.py             # System command execution
├── config.py              # Configuration and settings
├── requirements.txt       # Python dependencies
└── jarvis_pro.log        # Application log file (created on first run)
```

### Module Descriptions

**main.py**
- Orchestrates the entire application
- Manages the main event loop
- Coordinates between voice input, AI brain, and action execution

**brain.py**
- Uses OpenAI GPT-4 to interpret voice commands
- Provides context-aware responses
- Returns structured action instructions

**voice.py**
- Captures audio and recognizes speech using Google Speech Recognition
- Provides text-to-speech feedback using pyttsx3
- Handles microphone configuration and audio processing

**actions.py**
- Executes system commands (open applications, type text, etc.)
- Provides automation capabilities using pyautogui
- Includes Flex Mode demonstration routines

**config.py**
- Centralized configuration for all settings
- API keys and credentials
- Application behavior customization

---

## Configuration Options

Edit `config.py` to customize Jarvis Pro:

```python
# Wake Word
WAKE_WORD = "jarvis"

# Voice Settings
SPEECH_RATE = 150              # Words per minute for text-to-speech
SPEECH_VOLUME = 0.9            # Volume level (0.0-1.0)

# Application Behavior
LISTEN_ON_STARTUP = False      # Start listening automatically
AUTO_RESPOND = True            # Respond with voice to commands
DEBUG_MODE = True              # Enable debug logging

# Custom Applications
AUTO_OPEN_APPS = {
    "chrome": "start chrome",
    "notepad": "start notepad",
    # Add your own applications here
}
```

---

## How It Works

### Command Processing Flow

```
1. User says "Jarvis" (wake word detection)
   ↓
2. Voice module captures command via microphone
   ↓
3. Speech recognition converts audio to text
   ↓
4. AI Brain (OpenAI) analyzes command and returns action
   ↓
5. Action Executor performs system command
   ↓
6. Voice module provides text-to-speech feedback
```

### AI Decision Making

When you give a command, Jarvis Pro's AI processes it and decides:
- **SPEAK:** Respond to user with conversational text-to-speech
- **EXECUTE:** Perform system actions (open apps, type text, etc.)
- **INFO:** Provide information without system commands

Example AI Response:
```json
{
  "action_type": "EXECUTE",
  "action": "open_chrome",
  "confidence": 0.95,
  "requires_confirmation": false
}
```

---

## Flex Mode

Flex Mode demonstrates Jarvis Pro's automation capabilities:

1. Opens Google Chrome
2. Types a demonstration message
3. Opens Notepad
4. Types another message
5. Shows system automation in action

**Activate Flex Mode:**
- Say "Jarvis, show mode" or "Jarvis, flex"
- Or type "flex" in the terminal

---

## Troubleshooting

### Microphone Not Working
```
Problem: "Speech recognition error"
Solution:
1. Check Windows microphone settings (Settings → Sound → Input)
2. Test microphone in Windows Speech Recognition
3. Restart Jarvis Pro
4. Update audio drivers
```

### OpenAI API Error
```
Problem: "OpenAI API error"
Solution:
1. Verify API key is correct in config.py
2. Check internet connection
3. Ensure you have API credits at platform.openai.com
4. Check OpenAI service status
```

### Audio Playback Issues
```
Problem: Text-to-speech not working
Solution:
1. Check Windows volume settings
2. Verify speakers are working
3. Run: `python -m pyttsx3` to test TTS
4. Update audio drivers
```

### PyAudio Installation Issues (Windows)
```
Problem: Error installing pyaudio
Solution:
pip install pipwin
pipwin install pyaudio
```

### Speech Recognition Not Working
```
Problem: "Could not understand audio"
Solution:
1. Speak clearly and close to microphone
2. Reduce background noise
3. Increase microphone volume in Windows Settings
4. Check internet (requires Google Speech Recognition API)
```

---

## Performance Tips

1. **Faster Response Times:**
   - Close unnecessary applications
   - Reduce background processes
   - Ensure stable internet connection

2. **Better Voice Recognition:**
   - Use a quality microphone
   - Minimize background noise
   - Speak clearly and at normal pace
   - Position microphone 6-12 inches from mouth

3. **System Optimization:**
   - Set `DEBUG_MODE = False` in config.py for production
   - Regularly clear log files (jarvis_pro.log)
   - Keep Python and dependencies updated

---

## Advanced Customization

### Adding Custom Commands

Edit `config.py` to add custom applications:
```python
AUTO_OPEN_APPS = {
    "chrome": "start chrome",
    "notepad": "start notepad",
    "vscode": "start code",      # Add your custom apps
    "discord": "start discord",
}
```

### Changing Wake Word

Edit `config.py`:
```python
WAKE_WORD = "your_custom_wake_word"
```

### Custom Automation Scripts

Extend `actions.py` with new methods:
```python
def custom_action(self):
    # Your automation code here
    pass
```

---

## Logging

Jarvis Pro logs all activities to `jarvis_pro.log`:

```bash
# View logs
type jarvis_pro.log          # Windows
cat jarvis_pro.log           # Mac/Linux

# Enable debug mode in config.py for detailed logs
DEBUG_MODE = True
```

---

## API Costs

- **OpenAI API:** ~$0.003 per 1000 tokens (~150-200 words)
- Typical command: 0.001 - 0.01 USD
- Monitor usage at [platform.openai.com/account/usage](https://platform.openai.com/account/usage)

---

## Security Notes

⚠️ **Important:**
- Never commit your API key to version control
- Use environment variables for sensitive data in production
- Keep your API key confidential
- Monitor for unauthorized API usage

---

## Future Enhancements

Planned features for Jarvis Pro:
- 🌐 WhatsApp integration
- 👀 Screen vision AI (see what's on screen)
- 🎯 Always-on background listening
- 📊 Advanced data analysis automation
- 🔍 Improved wake word detection
- 🗣️ Multi-language support
- 🎨 GUI dashboard
- ☁️ Cloud synchronization

---

## Contributing

Improvements and bug reports are welcome! Areas for contribution:
- Enhanced speech recognition accuracy
- New automation capabilities
- UI/Dashboard development
- Documentation improvements
- Performance optimization

---

## License

Jarvis Pro is provided as-is for personal and educational use.

---

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review logs in `jarvis_pro.log`
3. Enable DEBUG_MODE for detailed information
4. Verify all dependencies are installed correctly

---

## Changelog

### Version 1.0.0 - Initial Release
- Core voice recognition
- AI-powered command processing
- System automation
- Flex Mode demonstration
- Complete logging system
- Cross-module architecture

---

**Made with ❤️ for intelligent automation**

*Jarvis Pro - Your personal AI assistant*
