# EchoCursor - Troubleshooting Guide

## 🔧 Installation Issues

### Problem: "Python is not recognized"
**Solution:**
1. Install Python from [python.org](https://python.org)
2. During installation, CHECK "Add Python to PATH"
3. Restart your terminal/command prompt
4. Test: `python --version`

### Problem: "pip install fails"
**Solution:**
```cmd
# Upgrade pip first
python -m pip install --upgrade pip

# Then try again
pip install -r requirements.txt
```

### Problem: "No module named 'pyaudio'"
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

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

**Linux (Fedora):**
```bash
sudo dnf install portaudio-devel
pip install pyaudio
```

---

## 🎤 Microphone Issues

### Problem: "No audio input devices found"
**Windows:**
1. Right-click speaker icon in taskbar
2. Click "Sounds" → "Recording" tab
3. Right-click empty space → "Show Disabled Devices"
4. Enable your microphone
5. Set as default device

**Mac:**
1. System Preferences → Sound → Input
2. Select your microphone
3. Test input level

**Linux:**
```bash
# Check audio devices
arecord -l

# Test recording
arecord -d 5 test.wav
aplay test.wav
```

### Problem: "Microphone permission denied"
**Windows:**
1. Settings → Privacy → Microphone
2. Enable "Allow apps to access your microphone"
3. Enable for Python/Terminal

**Mac:**
1. System Preferences → Security & Privacy → Microphone
2. Add Terminal/Python to allowed apps

**Linux:**
- Check PulseAudio/PipeWire permissions
- Run: `pulseaudio --check`

---

## ⌨️ Hotkey Issues

### Problem: "Hotkey doesn't work"
**Solutions:**
1. **Run as Administrator** (Windows)
   - Right-click `run.bat` → "Run as administrator"

2. **Check hotkey conflicts**
   - Try a different hotkey in Settings
   - Default: `Ctrl+Shift+Space`
   - Alternative: `Ctrl+Alt+V`

3. **Security software blocking**
   - Add EchoCursor to antivirus exceptions
   - Check firewall settings

### Problem: "Hotkey works but no widget appears"
**Solutions:**
1. Check if another window is fullscreen
2. Try minimizing other applications
3. Check display settings (multi-monitor)
4. Restart the application

---

## 📝 Transcription Issues

### Problem: "Model download stuck"
**Solutions:**
1. Check internet connection
2. Model is ~150MB, be patient
3. Check disk space
4. Manual download location: `~/.cache/huggingface/`

5. **Offline installation:**
```bash
# Download model manually
python -c "from faster_whisper import WhisperModel; WhisperModel('base')"
```

### Problem: "Transcription is inaccurate"
**Solutions:**
1. **Use larger model**
   - Settings → Transcription → Model Size
   - Try "small" or "medium" instead of "base"

2. **Speak clearly**
   - Moderate speaking pace
   - Reduce background noise
   - Position mic closer

3. **Adjust silence settings**
   - Settings → Advanced
   - Increase silence duration if it cuts off
   - Decrease if it waits too long

4. **Set language manually**
   - Settings → Transcription → Language
   - Select your language instead of "Auto-detect"

### Problem: "Transcription takes too long"
**Solutions:**
1. **Use smaller model**
   - Settings → Model Size → "tiny" or "base"

2. **Close other applications**
   - Free up CPU resources

3. **Check system requirements**
   - Minimum: 4GB RAM, dual-core CPU
   - Recommended: 8GB RAM, quad-core CPU

### Problem: "No text appears"
**Solutions:**
1. Check if target application has focus
2. Click in text field before activating
3. Try in Notepad first (simple test)
4. Check clipboard integration in Settings

---

## 🖥️ Application Issues

### Problem: "Application won't start"
**Solutions:**
1. **Check Python version**
```cmd
python --version
# Should be 3.8 or higher
```

2. **Run test script**
```cmd
python test_setup.py
```

3. **Check error messages**
   - Look for missing modules
   - Install missing dependencies

4. **Fresh installation**
```cmd
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

### Problem: "Application crashes during use"
**Solutions:**
1. Check terminal for error messages
2. Update dependencies:
```cmd
pip install --upgrade -r requirements.txt
```

3. Reset configuration:
   - Delete `~/.echocursor/config.json`
   - Restart application

4. Check system logs (Windows Event Viewer)

### Problem: "Widget appears in wrong position"
**Solutions:**
1. Check multi-monitor setup
2. Try on primary monitor first
3. Update display settings
4. Restart application

---

## 🔐 Permission Issues

### Problem: "Access denied" errors
**Windows:**
1. Run as Administrator
2. Check antivirus settings
3. Add to Windows Defender exceptions

**Mac:**
1. Grant Accessibility permissions
   - System Preferences → Security & Privacy → Privacy
   - Accessibility → Add Terminal/Python

2. Grant Input Monitoring permissions
   - Security & Privacy → Input Monitoring

**Linux:**
1. Add user to audio group:
```bash
sudo usermod -a -G audio $USER
```

2. Install required permissions package:
```bash
sudo apt-get install python3-xlib
```

---

## 🐛 Common Errors

### Error: "Could not find a version that satisfies the requirement"
**Solution:**
```cmd
# Update pip
python -m pip install --upgrade pip setuptools wheel

# Try again
pip install -r requirements.txt
```

### Error: "Microsoft Visual C++ 14.0 is required"
**Solution:**
- Download Visual C++ Build Tools
- Or use pre-compiled wheels: `pip install pipwin`

### Error: "SSL: CERTIFICATE_VERIFY_FAILED"
**Solution:**
```cmd
pip install --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### Error: "Tkinter not found"
**Linux:**
```bash
sudo apt-get install python3-tk
```

**Mac:**
```bash
brew install python-tk
```

---

## 📊 Performance Issues

### Problem: "High CPU usage"
**Solutions:**
1. Use smaller model (base or tiny)
2. Close unnecessary applications
3. Disable other speech recognition services
4. Check background processes

### Problem: "High memory usage"
**Solutions:**
1. Use smaller model
2. Restart application periodically
3. Close unused applications
4. Check for memory leaks (report if consistent)

---

## 🔄 Update Issues

### Problem: "New version doesn't work"
**Solutions:**
1. Uninstall old dependencies:
```cmd
pip uninstall -r requirements.txt -y
```

2. Install fresh:
```cmd
pip install -r requirements.txt
```

3. Clear cache:
```cmd
pip cache purge
```

4. Reset configuration:
   - Delete `~/.echocursor/` folder

---

## 📞 Getting Help

If you still have issues:

1. **Run diagnostics:**
```cmd
python test_setup.py
```

2. **Check logs:**
   - Look in terminal output
   - Check `~/.echocursor/` for logs

3. **Gather information:**
   - OS version
   - Python version
   - Error messages
   - Steps to reproduce

4. **Report the issue:**
   - Include all information above
   - Describe what you expected vs what happened
   - Include screenshots if helpful

---

## ✅ Verification Checklist

Before reporting issues, verify:
- [ ] Python 3.8+ installed
- [ ] All dependencies installed (`pip list`)
- [ ] Microphone working (test in other apps)
- [ ] Microphone permissions granted
- [ ] Running as administrator (if needed)
- [ ] No firewall/antivirus blocking
- [ ] Test script passes (`python test_setup.py`)
- [ ] Internet connection (for first run)
- [ ] Sufficient disk space (~500MB)
- [ ] No conflicting hotkeys

---

**Still stuck? Don't worry! Most issues are quick fixes.** 🔧

