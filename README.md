# EchoCursor 🎤

**The Smart Audio Transcription Tool for Your PC**

EchoCursor brings mobile-style voice typing to your desktop - a floating microphone widget that appears at your cursor position and transcribes speech directly where you're typing.

## ✨ Unique Features

### Core Functionality
- **Cursor-Aware Widget**: Mic appears exactly where your text cursor is blinking
- **Universal Compatibility**: Works in ANY application (text editors, browsers, IDEs, chat apps)
- **Global Hotkey**: Activate instantly with `Ctrl+Shift+Space`

### Smart Features
- 🧠 **Voice Command Editing**: "delete last word", "new paragraph", "undo that"
- 🌍 **Multi-Language Detection**: Auto-detects language being spoken
- 💻 **Developer Mode**: Special syntax for dictating code
- 🎯 **Smart Punctuation**: Auto-adds punctuation based on speech patterns
- 🔒 **Privacy-First**: Local processing with Faster-Whisper (no cloud required)

### Customization
- 🎨 Multiple themes for the floating widget
- ⚙️ Adjustable size, opacity, and position
- 🎤 Push-to-talk or voice-activated modes
- 📋 Clipboard integration

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Windows 10/11
- Microphone access

### Setup
```bash
# Clone or download the repository
cd EchoCursor

# Install dependencies
pip install -r requirements.txt

# Run the application
python echocursor.py
```

## 🎮 Usage

1. **Start the Application**: Run `python echocursor.py`
2. **Activate Recording**: Press `Ctrl+Shift+Space` anywhere
3. **Speak**: The floating mic widget appears at your cursor
4. **Auto-Insert**: Transcribed text appears where you were typing

### Voice Commands
- "delete last word" - Removes the last word
- "delete last sentence" - Removes the last sentence
- "new paragraph" - Adds a paragraph break
- "comma" / "period" / "question mark" - Insert punctuation
- "undo that" - Removes last transcription

### Developer Mode
Activate developer mode for code dictation:
- "function" → `function`
- "if statement" → `if () {}`
- "console log" → `console.log()`
- "camel case [words]" → `camelCaseWords`
- "snake case [words]" → `snake_case_words`

## ⚙️ Configuration

Right-click the system tray icon to access:
- Settings
- Theme selection
- Hotkey customization
- Language preferences
- Privacy controls

## 🔒 Privacy

EchoCursor respects your privacy:
- **Local processing** by default (uses Faster-Whisper)
- No data sent to cloud unless you enable cloud mode
- Recording history encrypted locally
- One-click delete all history

## 🛠️ Technology Stack

- **Python 3.8+**
- **PyAudio**: Audio capture
- **Faster-Whisper**: Local speech-to-text
- **Tkinter**: Lightweight GUI
- **Pynput**: Global hotkeys and cursor tracking
- **PyAutoGUI**: Text insertion

## 📝 License

MIT License - Feel free to modify and distribute

## 🤝 Contributing

Contributions welcome! This is a unique project designed to bring mobile-style voice typing to desktop environments.

---

**Made with ❤️ for productivity enthusiasts**

