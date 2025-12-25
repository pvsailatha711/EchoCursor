"""
Settings Window Module
Provides GUI for application settings configuration
"""

import tkinter as tk
from tkinter import ttk, messagebox


class SettingsWindow:
    """Settings configuration window"""
    
    def __init__(self, parent, config_manager, hotkey_manager):
        self.parent = parent
        self.config = config_manager
        self.hotkey_manager = hotkey_manager
        
        # Create window
        self.window = tk.Toplevel(parent)
        self.window.title("EchoCursor Settings")
        self.window.geometry("500x600")
        self.window.resizable(False, False)
        
        # Make modal
        self.window.transient(parent)
        self.window.grab_set()
        
        # Setup UI
        self.setup_ui()
        
        # Center window
        self.center_window()
    
    def setup_ui(self):
        """Setup settings UI"""
        # Create notebook for tabs
        notebook = ttk.Notebook(self.window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # General Settings Tab
        general_frame = ttk.Frame(notebook)
        notebook.add(general_frame, text="General")
        self.setup_general_tab(general_frame)
        
        # Transcription Settings Tab
        transcription_frame = ttk.Frame(notebook)
        notebook.add(transcription_frame, text="Transcription")
        self.setup_transcription_tab(transcription_frame)
        
        # Appearance Settings Tab
        appearance_frame = ttk.Frame(notebook)
        notebook.add(appearance_frame, text="Appearance")
        self.setup_appearance_tab(appearance_frame)
        
        # Advanced Settings Tab
        advanced_frame = ttk.Frame(notebook)
        notebook.add(advanced_frame, text="Advanced")
        self.setup_advanced_tab(advanced_frame)
        
        # Buttons at bottom
        button_frame = tk.Frame(self.window)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(
            button_frame,
            text="Save",
            command=self.save_settings,
            bg="#4CAF50",
            fg="white",
            padx=20,
            pady=5
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Reset to Defaults",
            command=self.reset_settings,
            bg="#FF6B35",
            fg="white",
            padx=20,
            pady=5
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Cancel",
            command=self.window.destroy,
            padx=20,
            pady=5
        ).pack(side=tk.RIGHT, padx=5)
    
    def setup_general_tab(self, parent):
        """Setup general settings tab"""
        # Hotkey setting
        hotkey_frame = tk.LabelFrame(parent, text="Activation Hotkey", padx=10, pady=10)
        hotkey_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(hotkey_frame, text="Global Hotkey:").grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.hotkey_var = tk.StringVar(value=self.config.get('hotkey'))
        hotkey_entry = tk.Entry(hotkey_frame, textvariable=self.hotkey_var, width=30)
        hotkey_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(
            hotkey_frame,
            text="Format: ctrl+shift+space, ctrl+alt+r, etc.",
            font=("Arial", 8),
            fg="gray"
        ).grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        # Auto punctuation
        punctuation_frame = tk.LabelFrame(parent, text="Text Formatting", padx=10, pady=10)
        punctuation_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.auto_punctuation_var = tk.BooleanVar(value=self.config.get('auto_punctuation'))
        tk.Checkbutton(
            punctuation_frame,
            text="Auto-add punctuation based on speech patterns",
            variable=self.auto_punctuation_var
        ).pack(anchor=tk.W, pady=5)
        
        self.clipboard_var = tk.BooleanVar(value=self.config.get('clipboard_integration'))
        tk.Checkbutton(
            punctuation_frame,
            text="Keep transcribed text in clipboard",
            variable=self.clipboard_var
        ).pack(anchor=tk.W, pady=5)
        
        self.developer_mode_var = tk.BooleanVar(value=self.config.get('developer_mode'))
        tk.Checkbutton(
            punctuation_frame,
            text="Enable Developer Mode (code dictation)",
            variable=self.developer_mode_var
        ).pack(anchor=tk.W, pady=5)
    
    def setup_transcription_tab(self, parent):
        """Setup transcription settings tab"""
        # Model size
        model_frame = tk.LabelFrame(parent, text="Transcription Model", padx=10, pady=10)
        model_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(model_frame, text="Model Size:").grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.model_var = tk.StringVar(value=self.config.get('model_size'))
        model_combo = ttk.Combobox(
            model_frame,
            textvariable=self.model_var,
            values=['tiny', 'base', 'small', 'medium', 'large'],
            state='readonly',
            width=27
        )
        model_combo.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(
            model_frame,
            text="Larger = More accurate but slower\nRecommended: base or small",
            font=("Arial", 8),
            fg="gray",
            justify=tk.LEFT
        ).grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        # Language
        language_frame = tk.LabelFrame(parent, text="Language", padx=10, pady=10)
        language_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(language_frame, text="Language:").grid(row=0, column=0, sticky=tk.W, pady=5)
        
        languages = [
            ('auto', 'Auto-detect'),
            ('en', 'English'),
            ('es', 'Spanish'),
            ('fr', 'French'),
            ('de', 'German'),
            ('it', 'Italian'),
            ('pt', 'Portuguese'),
            ('ru', 'Russian'),
            ('zh', 'Chinese'),
            ('ja', 'Japanese'),
            ('ko', 'Korean'),
        ]
        
        self.language_var = tk.StringVar(value=self.config.get('language'))
        language_combo = ttk.Combobox(
            language_frame,
            textvariable=self.language_var,
            values=[f"{code} - {name}" for code, name in languages],
            state='readonly',
            width=27
        )
        language_combo.grid(row=0, column=1, padx=5, pady=5)
        
        # Set current selection
        current_lang = self.config.get('language')
        for i, (code, name) in enumerate(languages):
            if code == current_lang:
                language_combo.current(i)
                break
    
    def setup_appearance_tab(self, parent):
        """Setup appearance settings tab"""
        # Theme
        theme_frame = tk.LabelFrame(parent, text="Widget Theme", padx=10, pady=10)
        theme_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(theme_frame, text="Theme:").grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.theme_var = tk.StringVar(value=self.config.get('theme'))
        theme_combo = ttk.Combobox(
            theme_frame,
            textvariable=self.theme_var,
            values=['default', 'dark', 'light', 'neon'],
            state='readonly',
            width=27
        )
        theme_combo.grid(row=0, column=1, padx=5, pady=5)
        
        # Theme previews
        preview_frame = tk.Frame(theme_frame)
        preview_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        themes_info = {
            'default': ('Orange/Red', '#FF6B35'),
            'dark': ('Dark Blue', '#2C3E50'),
            'light': ('Light Gray', '#ECF0F1'),
            'neon': ('Neon Cyan', '#00ffff')
        }
        
        for i, (theme_name, (desc, color)) in enumerate(themes_info.items()):
            frame = tk.Frame(preview_frame, width=100, height=40, bg=color, relief=tk.RAISED, borderwidth=2)
            frame.grid(row=0, column=i, padx=5)
            tk.Label(preview_frame, text=theme_name.capitalize(), font=("Arial", 8)).grid(row=1, column=i, pady=2)
    
    def setup_advanced_tab(self, parent):
        """Setup advanced settings tab"""
        # Audio settings
        audio_frame = tk.LabelFrame(parent, text="Audio Detection", padx=10, pady=10)
        audio_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(audio_frame, text="Silence Threshold:").grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.silence_threshold_var = tk.IntVar(value=self.config.get('silence_threshold', 500))
        threshold_scale = tk.Scale(
            audio_frame,
            from_=100,
            to=2000,
            orient=tk.HORIZONTAL,
            variable=self.silence_threshold_var,
            length=200
        )
        threshold_scale.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(
            audio_frame,
            text="Lower = More sensitive to quiet sounds",
            font=("Arial", 8),
            fg="gray"
        ).grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        tk.Label(audio_frame, text="Silence Duration (seconds):").grid(row=2, column=0, sticky=tk.W, pady=5)
        
        self.silence_duration_var = tk.DoubleVar(value=self.config.get('silence_duration', 1.5))
        duration_scale = tk.Scale(
            audio_frame,
            from_=0.5,
            to=5.0,
            resolution=0.5,
            orient=tk.HORIZONTAL,
            variable=self.silence_duration_var,
            length=200
        )
        duration_scale.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(
            audio_frame,
            text="How long to wait before stopping recording",
            font=("Arial", 8),
            fg="gray"
        ).grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        # Info
        info_frame = tk.LabelFrame(parent, text="Information", padx=10, pady=10)
        info_frame.pack(fill=tk.X, padx=10, pady=10)
        
        info_text = (
            "⚠️ Changing advanced settings may affect transcription quality.\n\n"
            "• Lower silence threshold = More sensitive\n"
            "• Longer silence duration = More patient recording\n"
            "• Larger model size = Better accuracy, slower processing"
        )
        
        tk.Label(
            info_frame,
            text=info_text,
            justify=tk.LEFT,
            font=("Arial", 9)
        ).pack(anchor=tk.W)
    
    def save_settings(self):
        """Save all settings"""
        try:
            # Save hotkey
            new_hotkey = self.hotkey_var.get()
            if new_hotkey != self.config.get('hotkey'):
                self.config.set('hotkey', new_hotkey)
                self.hotkey_manager.change_hotkey(new_hotkey)
            
            # Save other settings
            self.config.set('auto_punctuation', self.auto_punctuation_var.get())
            self.config.set('clipboard_integration', self.clipboard_var.get())
            self.config.set('developer_mode', self.developer_mode_var.get())
            self.config.set('model_size', self.model_var.get())
            
            # Parse language from combo box
            lang_selection = self.language_var.get()
            lang_code = lang_selection.split(' - ')[0]
            self.config.set('language', lang_code)
            
            self.config.set('theme', self.theme_var.get())
            self.config.set('silence_threshold', self.silence_threshold_var.get())
            self.config.set('silence_duration', self.silence_duration_var.get())
            
            messagebox.showinfo(
                "Settings Saved",
                "Settings have been saved successfully!\n\n"
                "Some changes may require restarting the application."
            )
            
            self.window.destroy()
            
        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Failed to save settings:\n{str(e)}"
            )
    
    def reset_settings(self):
        """Reset settings to defaults"""
        result = messagebox.askyesno(
            "Reset Settings",
            "Are you sure you want to reset all settings to defaults?"
        )
        
        if result:
            self.config.reset_to_defaults()
            messagebox.showinfo(
                "Settings Reset",
                "Settings have been reset to defaults.\n"
                "Please restart the application."
            )
            self.window.destroy()
    
    def center_window(self):
        """Center the window on screen"""
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f'{width}x{height}+{x}+{y}')

