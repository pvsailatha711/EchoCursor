#!/usr/bin/env python3
"""
EchoCursor Setup Test Script
Tests all components to ensure proper installation
"""

import sys
import platform

print("=" * 60)
print("EchoCursor - Setup Test")
print("=" * 60)
print()

# Test 1: Python Version
print("[Test 1] Checking Python version...")
python_version = sys.version_info
print(f"   Python {python_version.major}.{python_version.minor}.{python_version.micro}")

if python_version < (3, 8):
    print("   ❌ FAIL: Python 3.8 or higher required")
    sys.exit(1)
else:
    print("   ✅ PASS")
print()

# Test 2: Operating System
print("[Test 2] Checking operating system...")
os_name = platform.system()
print(f"   OS: {os_name} {platform.release()}")
print("   ✅ PASS")
print()

# Test 3: Required Modules
print("[Test 3] Checking required modules...")
required_modules = [
    ('tkinter', 'tkinter'),
    ('pyaudio', 'PyAudio'),
    ('numpy', 'NumPy'),
    ('faster_whisper', 'Faster-Whisper'),
    ('pynput', 'Pynput'),
    ('pyautogui', 'PyAutoGUI'),
    ('PIL', 'Pillow'),
    ('pyperclip', 'Pyperclip'),
]

all_modules_ok = True
for module_name, display_name in required_modules:
    try:
        __import__(module_name)
        print(f"   ✅ {display_name}")
    except ImportError:
        print(f"   ❌ {display_name} - NOT INSTALLED")
        all_modules_ok = False

if not all_modules_ok:
    print()
    print("   ❌ FAIL: Some modules are missing")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)
else:
    print("   ✅ PASS")
print()

# Test 4: Audio System
print("[Test 4] Checking audio system...")
try:
    import pyaudio
    audio = pyaudio.PyAudio()
    
    # Check for input devices
    device_count = audio.get_device_count()
    input_devices = 0
    
    for i in range(device_count):
        dev_info = audio.get_device_info_by_index(i)
        if dev_info['maxInputChannels'] > 0:
            input_devices += 1
    
    audio.terminate()
    
    if input_devices > 0:
        print(f"   Found {input_devices} audio input device(s)")
        print("   ✅ PASS")
    else:
        print("   ⚠️  WARNING: No audio input devices found")
        print("   Please check your microphone connection")
except Exception as e:
    print(f"   ❌ FAIL: {e}")
    all_modules_ok = False
print()

# Test 5: Whisper Model
print("[Test 5] Checking Whisper model...")
try:
    from faster_whisper import WhisperModel
    print("   Faster-Whisper is installed")
    print("   ℹ️  Note: Model will download on first use (~150MB)")
    print("   ✅ PASS")
except Exception as e:
    print(f"   ❌ FAIL: {e}")
    all_modules_ok = False
print()

# Test 6: Keyboard/Mouse Control
print("[Test 6] Checking keyboard/mouse control...")
try:
    import pyautogui
    import pynput
    
    # Test mouse position
    pos = pyautogui.position()
    print(f"   Current mouse position: {pos}")
    print("   ✅ PASS")
except Exception as e:
    print(f"   ❌ FAIL: {e}")
    all_modules_ok = False
print()

# Test 7: Configuration Directory
print("[Test 7] Checking configuration directory...")
try:
    from pathlib import Path
    config_dir = Path.home() / '.echocursor'
    print(f"   Config directory: {config_dir}")
    
    # Try to create it
    config_dir.mkdir(parents=True, exist_ok=True)
    
    if config_dir.exists():
        print("   ✅ PASS")
    else:
        print("   ❌ FAIL: Cannot create config directory")
except Exception as e:
    print(f"   ❌ FAIL: {e}")
print()

# Final Summary
print("=" * 60)
if all_modules_ok:
    print("✅ All tests passed!")
    print()
    print("EchoCursor is ready to use!")
    print()
    print("To start the application:")
    print("  • Windows: run.bat")
    print("  • Mac/Linux: python echocursor.py")
    print()
    print("First-time setup:")
    print("  1. Run the application")
    print("  2. Wait for Whisper model download (~150MB)")
    print("  3. Press Ctrl+Shift+Space to activate")
    print("  4. Speak and watch text appear!")
else:
    print("❌ Some tests failed!")
    print()
    print("Please fix the errors above and run this test again.")
    print()
    print("Common fixes:")
    print("  • Run: pip install -r requirements.txt")
    print("  • Check microphone permissions")
    print("  • Make sure you have Python 3.8+")
print("=" * 60)

