# EchoCursor - Architecture Documentation

## 🏗️ System Architecture

### Overview
EchoCursor is a modular desktop application built with Python, designed for local speech-to-text transcription with cursor-aware text insertion.

```
┌─────────────────────────────────────────────────────────────┐
│                     EchoCursor Application                   │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Main UI    │  │   Settings   │  │    Floating  │      │
│  │   Window     │  │    Window    │  │    Widget    │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                  │                  │              │
│         └──────────────────┴──────────────────┘              │
│                            │                                 │
│         ┌──────────────────┴──────────────────┐             │
│         │                                      │             │
│  ┌──────▼───────┐                    ┌────────▼────────┐   │
│  │   Hotkey     │                    │   Cursor        │   │
│  │   Manager    │                    │   Tracker       │   │
│  └──────┬───────┘                    └────────┬────────┘   │
│         │                                      │             │
│         │         ┌────────────────────────────┘             │
│         │         │                                          │
│  ┌──────▼─────────▼──────┐                                  │
│  │   Recording Controller │                                  │
│  └──────┬─────────────────┘                                  │
│         │                                                     │
│  ┌──────▼───────┐  ┌──────────────┐  ┌──────────────┐      │
│  │    Audio     │  │ Transcription│  │    Voice     │      │
│  │   Recorder   │─▶│    Engine    │─▶│   Commands   │      │
│  └──────────────┘  └──────┬───────┘  └──────┬───────┘      │
│                            │                  │              │
│                            └──────────────────┘              │
│                                    │                         │
│                            ┌───────▼────────┐               │
│                            │  Text Inserter │               │
│                            └───────┬────────┘               │
│                                    │                         │
│                                    ▼                         │
│                          ┌─────────────────┐                │
│                          │  Target App     │                │
│                          │  (Any text app) │                │
│                          └─────────────────┘                │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 📦 Module Structure

### Core Modules

#### 1. **echocursor.py** (Main Application)
- Entry point for the application
- Orchestrates all components
- Manages application lifecycle
- Handles UI event loop

**Key Classes:**
- `EchoCursorApp`: Main application controller

**Responsibilities:**
- Initialize all subsystems
- Coordinate between modules
- Handle application state
- Manage threading

---

#### 2. **audio_recorder.py** (Audio Capture)
- Captures audio from microphone
- Implements silence detection
- Provides audio level feedback
- Handles audio device management

**Key Classes:**
- `AudioRecorder`: Audio capture and processing

**Key Features:**
- Automatic silence detection
- Configurable thresholds
- Real-time audio level monitoring
- Multiple device support

**Dependencies:**
- PyAudio (audio I/O)
- NumPy (audio processing)

---

#### 3. **transcription_engine.py** (Speech-to-Text)
- Converts audio to text
- Manages Whisper model
- Handles language detection
- Provides model configuration

**Key Classes:**
- `TranscriptionEngine`: Speech-to-text conversion

**Key Features:**
- Local processing (privacy-first)
- Multiple model sizes
- Multi-language support
- Auto language detection
- Voice activity detection

**Dependencies:**
- Faster-Whisper (transcription)
- NumPy (audio processing)

**Models Available:**
- tiny (39M params) - Fast, basic accuracy
- base (74M params) - Balanced (default)
- small (244M params) - Better accuracy
- medium (769M params) - High accuracy
- large (1550M params) - Best accuracy

---

#### 4. **cursor_tracker.py** (Position Tracking)
- Tracks cursor position
- Manages screen coordinates
- Handles multi-monitor setups
- Provides position validation

**Key Classes:**
- `CursorTracker`: Cursor position management

**Key Features:**
- Real-time position tracking
- Screen boundary detection
- Multi-monitor support
- Position adjustment

**Dependencies:**
- PyAutoGUI (position detection)
- Pynput (mouse control)

---

#### 5. **floating_widget.py** (Visual Widget)
- Creates floating microphone widget
- Renders animations
- Displays audio feedback
- Manages widget lifecycle

**Key Classes:**
- `FloatingMicWidget`: Animated floating UI

**Key Features:**
- Cursor-aware positioning
- Real-time audio visualization
- Multiple themes
- Smooth animations
- State indicators (listening, processing, error)

**Dependencies:**
- Tkinter (GUI)
- Canvas (drawing)

**Visual States:**
- Listening: Pulsing mic with audio waves
- Processing: Spinning loader
- Error: Red indicator

---

#### 6. **hotkey_manager.py** (Global Hotkeys)
- Registers global hotkeys
- Handles key combinations
- Manages keyboard events
- Provides hotkey customization

**Key Classes:**
- `HotkeyManager`: Global hotkey handling

**Key Features:**
- System-wide hotkey capture
- Customizable key combinations
- Modifier key support
- Background listening

**Dependencies:**
- Pynput (keyboard control)

**Supported Modifiers:**
- Ctrl, Shift, Alt, Win/Cmd

---

#### 7. **text_inserter.py** (Text Injection)
- Inserts text at cursor position
- Simulates keyboard input
- Manages clipboard
- Handles special characters

**Key Classes:**
- `TextInserter`: Text insertion controller

**Key Features:**
- Clipboard-based insertion (reliable)
- Keyboard simulation fallback
- Special character support
- Undo/redo compatibility

**Dependencies:**
- PyAutoGUI (keyboard simulation)
- Pyperclip (clipboard management)

**Insertion Methods:**
1. Primary: Clipboard paste (Ctrl+V)
2. Fallback: Direct typing

---

#### 8. **voice_commands.py** (Command Processing)
- Processes voice commands
- Applies text formatting
- Handles punctuation
- Manages code patterns

**Key Classes:**
- `VoiceCommandProcessor`: Command parser and executor

**Key Features:**
- Voice command recognition
- Smart punctuation
- Auto-capitalization
- Code pattern matching
- Case conversion (camel, snake)

**Command Categories:**
1. Editing: delete, undo
2. Formatting: punctuation, paragraphs
3. Code: syntax patterns, case conversion

---

#### 9. **config_manager.py** (Configuration)
- Manages application settings
- Persists configuration
- Provides defaults
- Handles config migration

**Key Classes:**
- `ConfigManager`: Configuration management

**Key Features:**
- JSON-based storage
- Default values
- Automatic persistence
- Reset functionality

**Config Location:**
- `~/.echocursor/config.json`

**Stored Settings:**
- Hotkey configuration
- Theme selection
- Model preferences
- Audio settings
- UI preferences

---

#### 10. **settings_window.py** (Settings UI)
- Provides settings interface
- Handles user preferences
- Validates input
- Applies changes

**Key Classes:**
- `SettingsWindow`: Settings GUI

**Key Features:**
- Tabbed interface
- Real-time validation
- Theme previews
- Reset to defaults

**Settings Categories:**
1. General: Hotkeys, formatting
2. Transcription: Model, language
3. Appearance: Themes, UI
4. Advanced: Audio, performance

---

## 🔄 Data Flow

### Recording Flow
```
User Presses Hotkey
    ↓
Hotkey Manager Triggers
    ↓
Cursor Position Captured
    ↓
Floating Widget Appears
    ↓
Audio Recording Starts
    ↓
Audio Data Collected
    ↓
Silence Detected
    ↓
Recording Stops
    ↓
Audio Sent to Transcription
    ↓
Text Generated
    ↓
Voice Commands Processed
    ↓
Text Formatted
    ↓
Text Inserted at Cursor
    ↓
Widget Disappears
```

### Configuration Flow
```
Application Starts
    ↓
Config Manager Loads Settings
    ↓
Components Initialize with Config
    ↓
User Opens Settings
    ↓
Settings Window Displays Current Values
    ↓
User Modifies Settings
    ↓
Settings Validated
    ↓
Config Manager Saves Changes
    ↓
Components Update (if needed)
```

---

## 🧵 Threading Model

### Main Thread
- UI event loop (Tkinter)
- User interactions
- Widget rendering

### Background Threads
1. **Hotkey Listener Thread**
   - Monitors keyboard events
   - Triggers recording

2. **Recording Thread**
   - Captures audio
   - Processes audio data
   - Calls transcription

3. **Transcription Thread**
   - Runs Whisper model
   - Generates text
   - Returns results

### Thread Communication
- Queue-based messaging
- Thread-safe callbacks
- UI updates via `root.after()`

---

## 💾 Data Storage

### Configuration
- **Location**: `~/.echocursor/config.json`
- **Format**: JSON
- **Contents**: User preferences

### Models
- **Location**: `~/.cache/huggingface/`
- **Format**: Binary (Whisper models)
- **Size**: 39MB - 3GB (depending on model)

### Temporary Files
- Audio buffers (in-memory)
- No persistent audio storage (privacy)

---

## 🔒 Security Considerations

### Privacy
- All processing is local by default
- No network calls during transcription
- No audio data stored persistently
- No telemetry or analytics

### Permissions Required
- **Microphone**: Audio capture
- **Keyboard**: Hotkey listening, text insertion
- **Accessibility** (Mac): System-wide input monitoring

### Security Best Practices
- Minimal privilege principle
- No external API calls (default)
- Open source and auditable
- No user accounts or authentication

---

## 🔧 Extension Points

### Adding New Features

#### 1. New Voice Commands
Edit `src/voice_commands.py`:
```python
self.commands['new_command'] = [
    r'pattern1',
    r'pattern2'
]
```

#### 2. New Themes
Edit `src/floating_widget.py`:
```python
self.themes['new_theme'] = {
    'bg': '#color1',
    'pulse': '#color2',
    'text': '#color3'
}
```

#### 3. New Settings
Edit `src/config_manager.py`:
```python
self.defaults['new_setting'] = default_value
```

#### 4. Cloud Transcription
Create `src/cloud_transcription.py`:
- Implement same interface as `TranscriptionEngine`
- Add API key management
- Add provider selection

---

## 📊 Performance Characteristics

### Resource Usage
- **CPU**: 10-50% during transcription (depends on model)
- **Memory**: 200MB - 2GB (depends on model)
- **Disk**: ~500MB (model + dependencies)
- **Network**: 0 bytes (after initial setup)

### Latency
- **Hotkey Response**: <100ms
- **Widget Display**: <50ms
- **Transcription**: 0.5-3s (depends on model and audio length)
- **Text Insertion**: <50ms

### Scalability
- Single user application
- No concurrent transcription
- Sequential processing model

---

## 🧪 Testing Strategy

### Unit Tests (Planned)
- Individual module testing
- Mock external dependencies
- Test edge cases

### Integration Tests (Planned)
- Component interaction
- End-to-end workflows
- Error handling

### Manual Testing
- Run `test_setup.py` for system verification
- Run `demo.py` for feature demonstration
- Test in various applications

---

## 🔮 Future Architecture Improvements

### Planned Enhancements
1. **Plugin System**: Modular extensions
2. **API Layer**: REST API for integrations
3. **Database**: SQLite for history
4. **Cloud Sync**: Optional settings sync
5. **Multi-User**: Profile management

### Scalability Considerations
- Concurrent transcription support
- Distributed processing
- Model caching optimization
- Memory usage optimization

---

## 📚 Dependencies

### Core Dependencies
- **Python 3.8+**: Runtime environment
- **Tkinter**: GUI framework
- **PyAudio**: Audio I/O
- **Faster-Whisper**: Speech recognition
- **Pynput**: Input control
- **PyAutoGUI**: Automation
- **NumPy**: Numerical processing
- **Pyperclip**: Clipboard management
- **Pillow**: Image processing

### Development Dependencies
- **pip**: Package management
- **setuptools**: Build tools

---

## 🎯 Design Principles

1. **Privacy First**: Local processing by default
2. **Modularity**: Loosely coupled components
3. **Simplicity**: Easy to use and understand
4. **Extensibility**: Easy to add features
5. **Performance**: Optimized for responsiveness
6. **Reliability**: Robust error handling
7. **Cross-Platform**: Windows, Mac, Linux support

---

**EchoCursor Architecture** - Built for privacy, performance, and extensibility 🏗️

