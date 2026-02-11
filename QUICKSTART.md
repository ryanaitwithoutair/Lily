# 🚀 Quick Start Guide

## Installation Steps

### 1. Install Python
Download Python 3.8+ from https://www.python.org/downloads/
- ✅ Check "Add Python to PATH" during installation

### 2. Install Dependencies
```bash
cd advanced_voice_assistant
pip install -r requirements.txt
```

### 3. Get Free Groq API Key
1. Visit https://console.groq.com/keys
2. Sign up (it's free!)
3. Create new API key
4. Copy the key

### 4. Configure Environment
```bash
# Copy example file
copy .env.example .env

# Edit .env and add your key:
# GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxx
```

### 5. Run the Assistant
```bash
python main.py
```

## First Commands to Try

1. **"open chrome"** - Opens Google Chrome
2. **"play lofi on youtube"** - Opens YouTube and plays lofi music
3. **"google python tutorial"** - Searches Google
4. **"increase volume"** - Increases system volume
5. **"exit"** - Closes the assistant

## Common Issues

### Import Error
```
ModuleNotFoundError: No module named 'selenium'
```
**Solution**: Run `pip install -r requirements.txt`

### Microphone Not Working
**Solution**: 
- Check Windows Privacy Settings → Microphone
- Allow desktop apps to access microphone

### ChromeDriver Error
**Solution**: 
- First run automatically downloads ChromeDriver
- Make sure Chrome browser is installed

## Configuration Tips

### Faster Response
In `.env`:
```bash
RECORDING_DURATION=3  # Reduce from 5 to 3 seconds
```

### Disable Browser Automation
In `.env`:
```bash
ENABLE_BROWSER_AUTOMATION=false
```

### Change Log Level
In `.env`:
```bash
LOG_LEVEL=DEBUG  # More detailed logs
LOG_LEVEL=ERROR  # Only errors
```

## Testing

Test microphone:
```python
python -c "import sounddevice as sd; print(sd.query_devices())"
```

Test speech recognition:
```python
python -c "import speech_recognition as sr; print('Speech Recognition OK')"
```

## Need Help?

- Check `assistant.log` for error details
- Read full README.md for detailed documentation
- Open GitHub issue for bugs
