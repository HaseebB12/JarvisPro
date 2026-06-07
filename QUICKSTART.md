# ⚡ JARVIS PRO - QUICK START GUIDE

Get Jarvis Pro up and running in 5 minutes!

---

## 🚀 Installation (5 minutes)

### 1. Install Python 3.10+
Download from https://www.python.org/downloads/
- ✅ Check "Add Python to PATH"
- ✅ Click Install Now

### 2. Open Command Prompt or PowerShell
```bash
cd path\to\JarvisPro
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Add OpenAI API Key
Get free credits: https://platform.openai.com/api-keys

Edit `config.py`:
```python
OPENAI_API_KEY = "sk-your-api-key-here"  # Replace with your key
```

### 5. Run Jarvis Pro!
```bash
python main.py
```

---

## 🎤 First Commands

Once running, try these commands:

**Say the wake word first:** "Jarvis"

Then say:
- "Open chrome" - Opens Google Chrome
- "Open notepad" - Opens Notepad
- "Type hello" - Types "hello"
- "Flex" - Shows automation demo

---

## 🔧 Configuration (Optional)

Edit `config.py` to customize:

```python
WAKE_WORD = "jarvis"           # Change wake word
SPEECH_RATE = 150              # Adjust voice speed
DEBUG_MODE = True              # Enable debug info
```

---

## ❓ Troubleshooting

**Microphone not working?**
- Settings → Sound → Check microphone is selected
- Run: `python -m pyttsx3` to test voice

**OpenAI error?**
- Verify API key in `config.py`
- Check internet connection
- Visit https://platform.openai.com/account/usage to verify account

**PyAudio installation error?**
```bash
pip install pipwin
pipwin install pyaudio
```

---

## 📚 Full Documentation

See `README.md` for complete documentation, advanced features, and detailed troubleshooting.

---

## 💡 Tips

1. **Speak clearly** near microphone for better recognition
2. **Minimize background noise** for accurate speech recognition
3. **Check volume** in Windows Sound settings
4. **Use debug mode** (`DEBUG_MODE = True`) to see what's happening
5. **Monitor API usage** at https://platform.openai.com/account/usage

---

## 🎯 What's Next?

- Explore custom commands in `config.py`
- Add more applications to `AUTO_OPEN_APPS`
- Create custom automation in `actions.py`
- Join the community for more features!

---

**Enjoy using Jarvis Pro! 🤖**

Questions? Check README.md for detailed documentation.
