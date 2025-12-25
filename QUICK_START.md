# EchoCursor - Quick Start Guide

## 🚀 Installation (5 minutes)

### Step 1: Install Python
- Download Python 3.8+ from [python.org](https://python.org)
- ✅ **IMPORTANT**: Check "Add Python to PATH" during installation

### Step 2: Install EchoCursor
Open terminal/command prompt in the EchoCursor folder:

**Windows:**
```cmd
install.bat
```

**Mac/Linux:**
```bash
pip install -r requirements.txt
```

### Step 3: Run EchoCursor

**Windows:**
```cmd
run.bat
```

**Mac/Linux:**
```bash
python echocursor.py
```

---

## 🎤 First Use

1. **Start the application** - A window will appear
2. **Wait for model download** (first time only, ~150MB)
3. **Open any text editor** (Notepad, Word, browser, etc.)
4. **Press `Ctrl+Shift+Space`** - A floating mic appears!
5. **Speak clearly** - Watch your words appear!

---

## ✨ Pro Tips

### Voice Commands You Can Use:
- **"comma"** → ,
- **"period"** → .
- **"question mark"** → ?
- **"new paragraph"** → Creates paragraph break
- **"delete last word"** → Removes last word
- **"undo that"** → Removes last transcription

### Developer Mode Commands:
Enable in Settings, then say:
- **"function"** → `function`
- **"if statement"** → `if () {}`
- **"console log"** → `console.log()`
- **"camel case hello world"** → `helloWorld`
- **"snake case hello world"** → `hello_world`

---

## ⚙️ Settings

Click **Settings** in the main window to:
- Change hotkey (default: `Ctrl+Shift+Space`)
- Choose different themes
- Select language
- Adjust model size (larger = more accurate but slower)
- Tweak sensitivity

---

## 🔧 Troubleshooting

### "No module named 'pyaudio'" error
**Windows:**
```cmd
pip install pipwin
pipwin install pyaudio
```

**Mac:**
```bash
brew install portaudio
pip install pyaudio
```

**Linux:**
```bash
sudo apt-get install portaudio19-dev
pip install pyaudio
```

### Microphone not working
- Check Windows microphone permissions
- Go to Settings → Privacy → Microphone
- Enable microphone for Python/Terminal

### Hotkey not working
- Make sure you run as administrator (Windows)
- Check if another app uses the same hotkey
- Change hotkey in Settings

### Model download stuck
- Check internet connection
- The model is ~150MB, be patient
- Model location: `~/.cache/huggingface/`

---

## 🌟 Best Practices

1. **Speak clearly** with natural pauses
2. **Use voice commands** for formatting
3. **Adjust silence duration** in Settings if it cuts off too soon
4. **Test in Notepad first** before using in important apps
5. **Keep the main window open** (minimize it, don't close)

---

## 📧 Support

Having issues? Check:
- Main README.md for full documentation
- GitHub Issues (if available)
- Make sure all dependencies are installed

---

**Enjoy EchoCursor! 🎤✨**

