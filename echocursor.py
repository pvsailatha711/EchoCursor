#!/usr/bin/env python3
"""
EchoCursor - Smart Audio Transcription at Your Cursor
A unique desktop application that brings mobile-style voice typing to PC
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import queue
import time
import os
import sys
from pathlib import Path

# Import core modules
from src.audio_recorder import AudioRecorder
from src.transcription_engine import TranscriptionEngine
from src.cursor_tracker import CursorTracker
from src.floating_widget import FloatingMicWidget
from src.hotkey_manager import HotkeyManager
from src.text_inserter import TextInserter
from src.voice_commands import VoiceCommandProcessor
from src.config_manager import ConfigManager


class EchoCursorApp:
    """Main application class for EchoCursor"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("EchoCursor")
        self.root.geometry("400x500")
        
        # Initialize configuration
        self.config = ConfigManager()
        
        # Initialize components
        self.audio_recorder = AudioRecorder()
        self.transcription_engine = TranscriptionEngine(self.config)
        self.cursor_tracker = CursorTracker()
        self.text_inserter = TextInserter()
        self.voice_commands = VoiceCommandProcessor()
        
        # State management
        self.is_recording = False
        self.floating_widget = None
        self.transcription_queue = queue.Queue()
        
        # Setup UI
        self.setup_ui()
        
        # Setup hotkey manager
        self.hotkey_manager = HotkeyManager(
            self.config.get('hotkey', 'ctrl+shift+space'),
            self.toggle_recording
        )
        
        # Start background threads
        self.start_background_tasks()
        
        # Protocol for window close
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def setup_ui(self):
        """Setup the main application UI"""
        # Header
        header_frame = tk.Frame(self.root, bg="#FF6B35", height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="🎤 EchoCursor",
            font=("Arial", 24, "bold"),
            bg="#FF6B35",
            fg="white"
        )
        title_label.pack(pady=20)
        
        # Status Frame
        status_frame = tk.LabelFrame(self.root, text="Status", padx=10, pady=10)
        status_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.status_label = tk.Label(
            status_frame,
            text="Ready - Press Ctrl+Shift+Space to start",
            font=("Arial", 10),
            fg="green"
        )
        self.status_label.pack()
        
        # Info Frame
        info_frame = tk.LabelFrame(self.root, text="How to Use", padx=10, pady=10)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        info_text = tk.Text(info_frame, wrap=tk.WORD, height=15, font=("Arial", 9))
        info_text.pack(fill=tk.BOTH, expand=True)
        
        info_content = """
🎤 ACTIVATION
• Press Ctrl+Shift+Space anywhere to activate
• Floating mic appears at your cursor
• Speak naturally, text appears where you're typing

✨ VOICE COMMANDS
• "delete last word" - Remove last word
• "delete last sentence" - Remove last sentence
• "new paragraph" - Add paragraph break
• "comma" / "period" / "question mark" - Punctuation
• "undo that" - Remove last transcription

💻 DEVELOPER MODE
• "function" → function
• "if statement" → if () {}
• "console log" → console.log()
• "camel case hello world" → helloWorld
• "snake case hello world" → hello_world

🔒 PRIVACY
• All processing is LOCAL (no cloud)
• Your audio never leaves your computer
• No data collection or tracking

⚙️ SETTINGS
• Click Settings button below to customize
• Change hotkey, theme, language
• Adjust sensitivity and punctuation
        """
        
        info_text.insert("1.0", info_content)
        info_text.config(state=tk.DISABLED)
        
        # Buttons Frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.settings_btn = tk.Button(
            button_frame,
            text="⚙️ Settings",
            command=self.open_settings,
            font=("Arial", 10),
            bg="#4CAF50",
            fg="white",
            padx=20,
            pady=5
        )
        self.settings_btn.pack(side=tk.LEFT, padx=5)
        
        self.test_btn = tk.Button(
            button_frame,
            text="🎤 Test Recording",
            command=self.test_recording,
            font=("Arial", 10),
            bg="#2196F3",
            fg="white",
            padx=20,
            pady=5
        )
        self.test_btn.pack(side=tk.LEFT, padx=5)
        
    def toggle_recording(self):
        """Toggle recording state"""
        if self.is_recording:
            self.stop_recording()
        else:
            self.start_recording()
    
    def start_recording(self):
        """Start audio recording and show floating widget"""
        if self.is_recording:
            return
            
        # Get cursor position
        cursor_pos = self.cursor_tracker.get_cursor_position()
        
        # Create floating widget at cursor
        if self.floating_widget is None or not self.floating_widget.is_visible():
            self.floating_widget = FloatingMicWidget(
                cursor_pos,
                self.config.get('theme', 'default')
            )
            self.floating_widget.show()
        
        # Start recording
        self.is_recording = True
        self.status_label.config(text="🔴 Recording... Speak now!", fg="red")
        
        # Start audio capture in background
        threading.Thread(target=self._recording_thread, daemon=True).start()
        
    def stop_recording(self):
        """Stop audio recording and process transcription"""
        if not self.is_recording:
            return
            
        self.is_recording = False
        self.status_label.config(text="Processing... Please wait", fg="orange")
        
    def _recording_thread(self):
        """Background thread for recording audio"""
        try:
            # Record audio
            audio_data = self.audio_recorder.record_until_silence(
                callback=self._update_audio_levels
            )
            
            if audio_data is not None and len(audio_data) > 0:
                # Show processing state
                self.root.after(0, lambda: self.floating_widget.set_state('processing'))
                
                # Transcribe audio
                text = self.transcription_engine.transcribe(audio_data)
                
                if text:
                    # Process voice commands
                    processed_text = self.voice_commands.process(text)
                    
                    # Insert text at cursor position
                    if processed_text:
                        self.text_inserter.insert_text(processed_text)
                    
                    # Update UI
                    self.root.after(0, lambda: self.status_label.config(
                        text=f"✅ Inserted: {processed_text[:50]}...",
                        fg="green"
                    ))
                else:
                    self.root.after(0, lambda: self.status_label.config(
                        text="No speech detected",
                        fg="orange"
                    ))
            
        except Exception as e:
            print(f"Recording error: {e}")
            self.root.after(0, lambda: self.status_label.config(
                text=f"Error: {str(e)}",
                fg="red"
            ))
        finally:
            # Hide floating widget
            if self.floating_widget:
                self.root.after(0, lambda: self.floating_widget.hide())
            
            # Reset state
            self.root.after(0, lambda: self.status_label.config(
                text="Ready - Press Ctrl+Shift+Space to start",
                fg="green"
            ))
    
    def _update_audio_levels(self, level):
        """Update floating widget with audio levels"""
        if self.floating_widget and self.is_recording:
            self.root.after(0, lambda: self.floating_widget.update_audio_level(level))
    
    def test_recording(self):
        """Test recording functionality"""
        messagebox.showinfo(
            "Test Recording",
            "Click OK, then press Ctrl+Shift+Space and speak.\n\n"
            "Your speech will be transcribed and inserted at the cursor position.\n\n"
            "Open any text editor (Notepad, Word, browser) and try it!"
        )
    
    def open_settings(self):
        """Open settings window"""
        from src.settings_window import SettingsWindow
        SettingsWindow(self.root, self.config, self.hotkey_manager)
    
    def start_background_tasks(self):
        """Start background tasks"""
        # Start hotkey listener
        self.hotkey_manager.start()
        
    def on_closing(self):
        """Handle application closing"""
        # Stop hotkey listener
        self.hotkey_manager.stop()
        
        # Clean up
        if self.floating_widget:
            self.floating_widget.destroy()
        
        # Destroy window
        self.root.destroy()
        
    def run(self):
        """Run the application"""
        self.root.mainloop()


def main():
    """Main entry point"""
    print("=" * 50)
    print("EchoCursor - Smart Audio Transcription")
    print("=" * 50)
    print("\nInitializing application...")
    
    # Check if running with proper permissions
    try:
        app = EchoCursorApp()
        print("\n✅ Application started successfully!")
        print("📍 Press Ctrl+Shift+Space to activate recording")
        print("⚙️  Open the main window for settings and help\n")
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

