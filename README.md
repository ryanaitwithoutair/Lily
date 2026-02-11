# 🎙️ Advanced Windows Voice Assistant

A powerful, secure voice-controlled AI assistant for Windows with **browser automation** and **desktop control** capabilities. Unlike basic assistants that only open applications, this assistant can control them - play specific videos on YouTube, search websites, compose emails, and much more!

## 🌟 Key Features

### 1. **Intelligent Voice Control**
- High-accuracy speech recognition (Google Speech API)
- AI-powered intent classification (Groq API)
- Fallback to local rule-based classification

### 2. **Browser Automation** (Selenium)
- 🎵 **YouTube**: Play specific videos/music, search content
- 📧 **Gmail**: Compose emails with recipients
- 🔍 **Google**: Perform web searches
- 🐙 **GitHub**: Search repositories
- 📚 **StackOverflow**: Search programming questions
- 🛒 **Amazon**: Search products
- 🎬 **Netflix**: Search shows/movies

### 3. **Desktop Automation** (PyAutoGUI)
- Volume control (up, down, mute)
- Screenshot capture
- Keyboard shortcuts
- Mouse control

### 4. **Security-First Design**
- AI only classifies intent (returns JSON)
- No AI-generated code execution
- Validation layer with allow-lists
- Confidence filtering

## 🏗️ Architecture

```
Voice Input → Speech-to-Text → AI Intent Classifier → Validator → Executor
                                                                      ↓
                                                    Browser Automation / Desktop Control
```

## 📋 Example Commands

### Basic Application Launch
```
"open chrome"
"open notepad"
"open calculator"
```

### Advanced YouTube Control
```
"play lofi on youtube"          → Opens YouTube, searches "lofi hip hop radio", plays first video
"play python tutorial"          → Searches and plays Python tutorial
"search cats on youtube"        → Searches without autoplay
```

### Web Search
```
"google how to bake a cake"     → Google search
"search python on github"       → GitHub repository search
"find react on stackoverflow"   → StackOverflow search
```

### Email Composition
```
"compose email"                 → Opens Gmail compose window
"send email to john"            → Opens compose with recipient
```

### System Control
```
"increase volume"
"decrease volume"
"mute"
"take screenshot"
```

### Exit
```
"exit"
"quit"
"goodbye"
```

## 🚀 Installation

### Prerequisites
- Windows 10/11
- Python 3.8+
- Microphone
- Internet connection
- Google Chrome (for browser automation)

### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/advanced-voice-assistant.git
cd advanced-voice-assistant
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure API Key
1. Get a free Groq API key: https://console.groq.com/keys
2. Copy `.env.example` to `.env`
3. Edit `.env` and add your API key:

```bash
GROQ_API_KEY=your_api_key_here
```

### Step 4: Run the Assistant
```bash
python main.py
```

## ⚙️ Configuration

Edit `config/settings.py` to customize:

### Add Custom Applications
```python
APP_MAPPINGS = {
    "myapp": "myapp.exe",
    "steam": "steam.exe",
    # Add more...
}
```

### Add Custom Websites
```python
WEBSITE_ACTIONS = {
    "mysite": {
        "url": "https://mysite.com",
        "actions": {
            "search": {
                "search_box": "//input[@name='q']",
                "query": "{query}"
            }
        }
    }
}
```

### Adjust Security Settings
```python
ENABLE_BROWSER_AUTOMATION = True   # Set to False to disable
ENABLE_DESKTOP_AUTOMATION = True   # Set to False to disable
ENABLE_FILE_OPERATIONS = False     # Keep False for security
MIN_CONFIDENCE = "medium"          # high/medium/low
```

### Audio Settings
```python
RECORDING_DURATION = 5     # Seconds to record
SAMPLE_RATE = 16000        # Audio sample rate
```

## 🔒 Security

### Multi-Layer Security
1. **AI Classification Only**: AI never executes code, only returns JSON
2. **Intent Validation**: All intents validated against allow-list
3. **Confidence Filtering**: Low-confidence commands rejected
4. **No Code Injection**: All commands pre-defined and mapped
5. **Explicit Permissions**: Browser/Desktop automation can be disabled

### What's NOT Allowed
- File system operations (disabled by default)
- System shutdown/restart commands
- Registry modifications
- Network configurations
- Installing/uninstalling software

## 🛠️ Troubleshooting

### "Could not understand audio"
- Speak clearly and closer to microphone
- Reduce background noise
- Check microphone permissions in Windows Settings

### "Microphone error"
- Check if microphone is connected and working
- Test in Windows Sound Settings
- Try different recording duration in `.env`

### Browser automation fails
- Ensure Chrome is installed
- Check internet connection
- First run downloads ChromeDriver automatically

### AI classifier fails
- Check GROQ_API_KEY in `.env`
- Verify internet connection
- Falls back to local classifier automatically

## 📊 Logging

Logs are saved to `assistant.log` with:
- Timestamp
- Component name
- Log level (INFO, WARNING, ERROR)
- Message details

Adjust logging level in `.env`:
```bash
LOG_LEVEL=INFO    # DEBUG, INFO, WARNING, ERROR
```

## 🔧 Advanced Usage

### Using Without AI (Offline Mode)
Simply don't set `GROQ_API_KEY` in `.env`. The assistant will use local rule-based classification (limited accuracy but works offline).

### Headless Browser Mode
In `config/settings.py`:
```python
HEADLESS_BROWSER = True
```

### Custom Wake Word (Future Enhancement)
Install Porcupine wake word engine:
```bash
pip install pvporcupine
```

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional website integrations
- More system control commands
- Wake word detection
- Multi-language support
- GUI interface

## 📝 License

MIT License - see LICENSE file

## 🙏 Credits

- **Speech Recognition**: Google Speech API
- **AI Classification**: Groq (Llama 3.3)
- **Browser Automation**: Selenium WebDriver
- **Desktop Automation**: PyAutoGUI

## 📞 Support

- Issues: GitHub Issues
- Discussions: GitHub Discussions
- Email: your.email@example.com

## 🗺️ Roadmap

- [ ] Wake word detection ("Hey Assistant")
- [ ] Multi-step command chaining
- [ ] Voice feedback (text-to-speech)
- [ ] GUI dashboard
- [ ] Command history and favorites
- [ ] Profile management (work/personal)
- [ ] Plugin system for extensions
- [ ] Cross-platform support (macOS, Linux)

---

**Made with ❤️ for productivity enthusiasts**
