# 📁 Project Structure

```
advanced_voice_assistant/
│
├── main.py                      # Main entry point
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore rules
├── LICENSE                      # MIT License
│
├── README.md                    # Main documentation
├── QUICKSTART.md               # Quick installation guide
├── EXAMPLES.md                 # Detailed usage examples
├── PROJECT_STRUCTURE.md        # This file
│
├── config/                      # Configuration
│   ├── __init__.py
│   └── settings.py             # All settings and mappings
│
├── modules/                     # Core modules
│   ├── __init__.py
│   ├── models.py               # Pydantic data models
│   ├── voice_capture.py        # Audio recording
│   ├── speech_to_text.py       # Speech recognition
│   ├── intent_classifier.py    # AI intent classification
│   ├── local_intent_classifier.py  # Rule-based fallback
│   ├── validator.py            # Security validation
│   ├── executor.py             # Command execution
│   ├── browser_automation.py   # Selenium browser control
│   └── desktop_automation.py   # PyAutoGUI desktop control
│
├── utils/                       # Utilities
│   ├── __init__.py
│   └── helpers.py              # Helper functions
│
└── tests/                       # Test scripts
    └── test_components.py      # Component tests
```

## File Descriptions

### Root Files

**main.py**
- Entry point of the application
- Initializes all components
- Main execution loop
- Error handling and logging

**requirements.txt**
- Lists all Python dependencies
- Run: `pip install -r requirements.txt`

**.env.example**
- Template for environment variables
- Copy to `.env` and configure
- Contains API keys, feature flags, settings

### Configuration (`config/`)

**settings.py**
- All configuration in one place
- Application mappings
- Website action definitions
- System prompts for AI
- Feature flags
- Logging settings

### Core Modules (`modules/`)

**models.py**
- Pydantic data models
- Intent schema definition
- Validation rules

**voice_capture.py**
- Records audio from microphone
- Uses sounddevice library
- Saves to WAV file
- Error handling for audio devices

**speech_to_text.py**
- Converts audio to text
- Google Speech Recognition API
- Noise adjustment
- Error handling

**intent_classifier.py**
- AI-powered intent classification
- Uses Groq API (Llama 3.3)
- JSON response parsing
- Advanced action detection

**local_intent_classifier.py**
- Rule-based intent classification
- No API required (offline mode)
- Pattern matching
- Fallback when AI unavailable

**validator.py**
- Security validation layer
- Intent whitelist checking
- Confidence filtering
- Target validation

**executor.py**
- Executes validated commands
- Routes to appropriate handlers
- Manages browser/desktop automation
- Error handling

**browser_automation.py**
- Selenium WebDriver control
- YouTube video playback
- Web searches
- Gmail composition
- Website-specific actions

**desktop_automation.py**
- PyAutoGUI desktop control
- Keyboard automation
- Mouse control
- Volume control
- Screenshots

### Utilities (`utils/`)

**helpers.py**
- Command history tracking
- System information
- Dependency checking
- Utility functions

### Tests (`tests/`)

**test_components.py**
- Component unit tests
- Integration tests
- Validation tests

## Data Flow

```
User Voice
    ↓
[VoiceCapture] → temp_audio.wav
    ↓
[SpeechToText] → "play lofi on youtube"
    ↓
[IntentClassifier] → Intent(intent="play_video", target="youtube", ...)
    ↓
[Validator] → Validated Intent
    ↓
[Executor] → Routes to handler
    ↓
[BrowserAutomation] → Opens YouTube, searches, plays video
    ↓
Success ✓
```

## Configuration Files

### `.env` (create from `.env.example`)
```bash
GROQ_API_KEY=gsk_xxxxx
RECORDING_DURATION=5
ENABLE_BROWSER_AUTOMATION=true
ENABLE_DESKTOP_AUTOMATION=true
LOG_LEVEL=INFO
```

### Generated Files (not in repo)
```
temp_audio.wav          # Temporary audio recording
assistant.log           # Application logs
command_history.json    # Command history
screenshot.png          # Screenshots (if taken)
```

## Key Dependencies

### Audio
- **sounddevice**: Microphone recording
- **scipy**: Audio file I/O
- **numpy**: Audio data processing

### Speech Recognition
- **SpeechRecognition**: Google Speech API wrapper

### AI & Validation
- **groq**: Groq API client
- **pydantic**: Data validation

### Automation
- **selenium**: Browser automation
- **webdriver-manager**: Chrome driver management
- **pyautogui**: Desktop automation
- **pygetwindow**: Window management

### Utilities
- **fuzzywuzzy**: Fuzzy string matching
- **python-dotenv**: Environment variables
- **keyboard**: Keyboard events
- **psutil**: System information

## Extension Points

### Adding New Applications
Edit `config/settings.py`:
```python
APP_MAPPINGS = {
    "myapp": "myapp.exe",
    # Add more...
}
```

### Adding New Websites
Edit `config/settings.py`:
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

### Adding New Intents
1. Add to `ALLOWED_INTENTS` in `config/settings.py`
2. Update Intent model pattern in `modules/models.py`
3. Add handler in `modules/executor.py`
4. Update AI prompt in `config/settings.py`

### Adding New Actions
1. Create method in appropriate automation class
2. Add routing in `executor.py`
3. Update documentation

## Security Considerations

### What AI Can Do
- ✅ Classify user intent
- ✅ Extract parameters
- ✅ Return structured JSON

### What AI Cannot Do
- ❌ Execute code
- ❌ Access file system
- ❌ Modify system settings
- ❌ Run arbitrary commands

### Validation Layers
1. **Intent Whitelist**: Only allowed intents pass
2. **Confidence Filter**: Low confidence rejected
3. **Parameter Validation**: Required fields checked
4. **Pydantic Schema**: Type validation
5. **Explicit Mapping**: Only predefined actions execute

## Performance

### Typical Response Time
- Voice capture: 5 seconds (configurable)
- Speech-to-text: 1-2 seconds
- AI classification: 0.5-1 seconds
- Execution: <1 second
- **Total: ~7-9 seconds**

### Optimization Tips
- Reduce `RECORDING_DURATION` to 3 seconds
- Use local classifier (instant, but less accurate)
- Enable headless browser mode
- Adjust `BROWSER_WAIT_TIME`

## Troubleshooting Guide

### Check Dependencies
```bash
python tests/test_components.py
```

### Enable Debug Logging
In `.env`:
```bash
LOG_LEVEL=DEBUG
```

### View Logs
```bash
cat assistant.log
```

### Test Microphone
```bash
python -c "import sounddevice as sd; print(sd.query_devices())"
```

## Future Enhancements

### Planned Features
- Wake word detection
- Text-to-speech feedback
- GUI dashboard
- Multi-language support
- Plugin system
- Command chaining
- Profile management

### Integration Ideas
- Spotify API control
- Microsoft Office automation
- Slack bot integration
- Calendar management
- File operations
- System monitoring
