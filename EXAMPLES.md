# 📚 Detailed Usage Examples

## Table of Contents
1. [Basic Commands](#basic-commands)
2. [YouTube Automation](#youtube-automation)
3. [Web Search](#web-search)
4. [Email Automation](#email-automation)
5. [System Control](#system-control)
6. [Advanced Workflows](#advanced-workflows)

---

## Basic Commands

### Opening Applications
```
You: "open chrome"
Assistant: ✓ Launched: chrome.exe

You: "open notepad"
Assistant: ✓ Launched: notepad.exe

You: "open calculator"
Assistant: ✓ Launched: calc.exe

You: "launch spotify"
Assistant: ✓ Launched: spotify.exe
```

### Opening Websites
```
You: "go to youtube"
Assistant: ✓ Opened: https://www.youtube.com

You: "open github"
Assistant: ✓ Opened: https://github.com

You: "navigate to gmail"
Assistant: ✓ Opened: https://mail.google.com
```

---

## YouTube Automation

### Play Specific Music
```
You: "play lofi on youtube"
Assistant: 
  🧠 Intent: play_video
     Target: youtube
     Action: play_lofi
     Parameters: {'query': 'lofi hip hop radio'}
  ✓ Intent validated
  ✓ Playing: lofi hip hop radio
```

### Play Specific Videos
```
You: "play python tutorial on youtube"
Assistant:
  🧠 Intent: play_video
     Target: youtube
     Action: play_music
     Parameters: {'query': 'python tutorial'}
  ✓ Playing: python tutorial

You: "watch cat videos on youtube"
Assistant: ✓ Playing: cat videos
```

### Search Without Autoplay
```
You: "search for meditation music on youtube"
Assistant:
  🧠 Intent: browser_action
     Target: youtube
     Action: search
     Parameters: {'query': 'meditation music'}
  ✓ Searched youtube for: meditation music
```

---

## Web Search

### Google Search
```
You: "google how to bake a cake"
Assistant:
  🧠 Intent: search
     Target: google
     Parameters: {'query': 'how to bake a cake'}
  ✓ Searched Google for: how to bake a cake

You: "search for python pandas tutorial"
Assistant: ✓ Searched Google for: python pandas tutorial
```

### GitHub Search
```
You: "search python on github"
Assistant:
  🧠 Intent: search
     Target: github
     Parameters: {'query': 'python'}
  ✓ Searched github for: python

You: "find react repositories on github"
Assistant: ✓ Searched github for: react repositories
```

### StackOverflow Search
```
You: "search javascript promises on stackoverflow"
Assistant: ✓ Searched stackoverflow for: javascript promises

You: "find python decorators on stackoverflow"
Assistant: ✓ Searched stackoverflow for: python decorators
```

### Amazon Search
```
You: "search wireless mouse on amazon"
Assistant: ✓ Searched amazon for: wireless mouse
```

---

## Email Automation

### Compose New Email
```
You: "compose email"
Assistant:
  🧠 Intent: send_email
     Target: gmail
     Action: compose
  ✓ Gmail compose window opened
```

### Compose with Recipient
```
You: "send email to john"
Assistant:
  🧠 Intent: send_email
     Target: gmail
     Action: compose
     Parameters: {'to': 'john'}
  ✓ Gmail compose window opened
  (Recipient field pre-filled with: john)
```

### Compose with Subject (AI Mode Only)
```
You: "compose email to sarah about meeting"
Assistant:
  🧠 Intent: send_email
     Parameters: {
       'to': 'sarah',
       'subject': 'meeting'
     }
  ✓ Gmail compose window opened
```

---

## System Control

### Volume Control
```
You: "increase volume"
Assistant:
  🧠 Intent: system_control
     Target: volume
     Action: increase
  ✓ Pressed key: volumeup (2 times)

You: "decrease volume"
Assistant: ✓ Pressed key: volumedown (2 times)

You: "mute"
Assistant: ✓ Pressed key: volumemute
```

### Screenshots
```
You: "take screenshot"
Assistant:
  🧠 Intent: system_control
     Target: screenshot
  ✓ Screenshot saved: screenshot.png
```

---

## Advanced Workflows

### Multi-Step Research
```
1. You: "open chrome"
   Assistant: ✓ Launched: chrome.exe

2. You: "search machine learning on github"
   Assistant: ✓ Searched github for: machine learning

3. You: "google machine learning tutorial"
   Assistant: ✓ Searched Google for: machine learning tutorial

4. You: "play machine learning course on youtube"
   Assistant: ✓ Playing: machine learning course
```

### Study Session
```
1. You: "open spotify"
   Assistant: ✓ Launched: spotify.exe

2. You: "play study music on youtube"
   Assistant: ✓ Playing: study music

3. You: "open vscode"
   Assistant: ✓ Launched: code.exe

4. You: "search python decorators on stackoverflow"
   Assistant: ✓ Searched stackoverflow for: python decorators
```

### Content Creation Workflow
```
1. You: "open chrome"
   Assistant: ✓ Launched: chrome.exe

2. You: "search trending topics on youtube"
   Assistant: ✓ Searched youtube for: trending topics

3. You: "compose email"
   Assistant: ✓ Gmail compose window opened

4. You: "open word"
   Assistant: ✓ Launched: winword.exe
```

---

## Command Patterns

### Pattern 1: Open + Action
```
"open [website] and [action]"

Examples:
- "open youtube and play lofi"
- "open gmail and compose email"
- "open google and search python"
```

### Pattern 2: Action + Target
```
"[action] [query] on [website]"

Examples:
- "play lofi on youtube"
- "search python on github"
- "find tutorials on stackoverflow"
```

### Pattern 3: Direct Action
```
"[action] [query]"

Examples:
- "google python tutorial"
- "play music" (defaults to YouTube)
- "search cats" (defaults to Google)
```

---

## Tips for Best Results

### 1. **Speak Clearly**
- Pause briefly before and after speaking
- Speak at normal pace
- Minimize background noise

### 2. **Be Specific**
❌ Bad: "play music"
✅ Good: "play lofi music on youtube"

❌ Bad: "search"
✅ Good: "search python tutorial on google"

### 3. **Use Natural Language**
Both work equally well:
- "open chrome" ✓
- "launch google chrome" ✓
- "start browser" ✓

### 4. **Wait for Confirmation**
Always wait for the "✓" checkmark before issuing next command

### 5. **Check Logs**
If something fails, check `assistant.log` for details

---

## Troubleshooting Examples

### Issue: Command Not Recognized
```
You: "play some music"
Assistant:
  💬 I didn't understand that command
  
Solution: Be more specific
You: "play lofi music on youtube"
Assistant: ✓ Playing: lofi music on youtube
```

### Issue: Low Confidence
```
You: [unclear audio]
Assistant:
  ⚠️  Rejected: Confidence 'low' below minimum 'medium'
  
Solution: Speak more clearly or closer to microphone
```

### Issue: No Speech Detected
```
You: [too quiet]
Assistant:
  ⏭️  No speech detected, try again...
  
Solution: 
- Speak louder
- Check microphone permissions
- Adjust RECORDING_DURATION in .env
```

---

## Exit Commands

Any of these will close the assistant:
- "exit"
- "quit"
- "close"
- "stop"
- "goodbye"
- "bye"

Or press `Ctrl+C` to interrupt
