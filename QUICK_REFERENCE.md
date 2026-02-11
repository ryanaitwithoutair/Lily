# 🚀 Quick Reference Card

## Installation (5 Minutes)
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Setup environment
copy .env.example .env
# Edit .env and add: GROQ_API_KEY=your_key_here

# 3. Verify setup
python setup_check.py

# 4. Run assistant
python main.py
```

## Most Useful Commands

### YouTube
- **"play lofi on youtube"** - Plays lofi music automatically
- **"play [anything] on youtube"** - Searches and plays video
- **"search [topic] on youtube"** - Searches without autoplay

### Web Search
- **"google [query]"** - Google search
- **"search [query] on github"** - GitHub search
- **"find [query] on stackoverflow"** - StackOverflow search

### Applications
- **"open chrome"** - Opens Google Chrome
- **"open notepad"** - Opens Notepad
- **"open calculator"** - Opens Calculator

### Email
- **"compose email"** - Opens Gmail compose
- **"send email to [name]"** - Composes with recipient

### System
- **"increase volume"** - Volume up
- **"decrease volume"** - Volume down
- **"mute"** - Mute/unmute

### Exit
- **"exit"** or **"quit"** - Closes assistant

## File Structure
```
advanced_voice_assistant/
├── main.py              # Run this
├── setup_check.py       # Verify setup
├── requirements.txt     # Dependencies
├── .env.example         # Config template
├── config/             # Settings
├── modules/            # Core logic
├── utils/              # Helpers
└── tests/              # Tests
```

## Troubleshooting

**No speech detected?**
→ Speak louder, check microphone permissions

**AI classifier failed?**
→ Check GROQ_API_KEY in .env
→ Falls back to local mode automatically

**Browser automation not working?**
→ Install Google Chrome
→ First run downloads driver automatically

**Import errors?**
→ Run: pip install -r requirements.txt

## Configuration (.env)

```bash
# Required for AI mode (free at console.groq.com)
GROQ_API_KEY=gsk_xxxxxxxxxxxxx

# Optional settings
RECORDING_DURATION=5
ENABLE_BROWSER_AUTOMATION=true
ENABLE_DESKTOP_AUTOMATION=true
LOG_LEVEL=INFO
```

## Get Help

- Read: README.md (full documentation)
- Examples: EXAMPLES.md (detailed usage)
- Setup: QUICKSTART.md (installation guide)
- Logs: assistant.log (error details)

## Tips

✅ Speak clearly and wait for "✓" confirmation
✅ Be specific: "play lofi on youtube" not "play music"
✅ Check logs if something fails
✅ Use Ctrl+C to interrupt

❌ Don't speak too fast
❌ Don't issue multiple commands at once
❌ Don't expect 100% accuracy without API key

## Key Features

🎯 **Smart Intent Recognition** - Understands complex commands
🌐 **Browser Automation** - Controls YouTube, Gmail, Google
🖥️ **Desktop Control** - Volume, screenshots, keyboard
🔒 **Secure** - AI only classifies, never executes
⚡ **Fast** - Groq API responds in <1 second
🔄 **Fallback** - Works offline with local classifier

## Support

Issues? Check:
1. assistant.log for errors
2. python setup_check.py for setup issues
3. EXAMPLES.md for command examples
4. README.md for full documentation
