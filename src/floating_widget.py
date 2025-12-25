"""
Floating Mic Widget Module
Creates an attractive floating microphone widget at cursor position
"""

import tkinter as tk
from tkinter import Canvas
import math


class FloatingMicWidget:
    """Floating microphone widget with visual feedback"""
    
    def __init__(self, position, theme='default'):
        self.position = position
        self.theme = theme
        self.window = None
        self.canvas = None
        self.state = 'listening'  # listening, processing, error
        self.audio_level = 0.0
        self.animation_frame = 0
        
        # Widget dimensions
        self.size = 120
        self.visible = False
        
        # Theme colors
        self.themes = {
            'default': {
                'bg': '#FF6B35',
                'pulse': '#FF8C42',
                'text': 'white'
            },
            'dark': {
                'bg': '#2C3E50',
                'pulse': '#3498DB',
                'text': 'white'
            },
            'light': {
                'bg': '#ECF0F1',
                'pulse': '#3498DB',
                'text': 'black'
            },
            'neon': {
                'bg': '#1a1a2e',
                'pulse': '#00ffff',
                'text': '#00ffff'
            }
        }
        
        self.current_theme = self.themes.get(theme, self.themes['default'])
    
    def show(self):
        """Show the floating widget"""
        if self.window is not None:
            return
        
        # Create transparent top-level window
        self.window = tk.Toplevel()
        self.window.overrideredirect(True)  # Remove window decorations
        self.window.attributes('-topmost', True)  # Always on top
        self.window.attributes('-alpha', 0.95)  # Slight transparency
        
        # Position window
        x, y = self.position
        self.window.geometry(f"{self.size}x{self.size}+{x}+{y}")
        
        # Create canvas for drawing
        self.canvas = Canvas(
            self.window,
            width=self.size,
            height=self.size,
            bg='black',
            highlightthickness=0
        )
        self.canvas.pack()
        
        # Make window click-through on Windows (optional)
        try:
            self.window.wm_attributes('-transparentcolor', 'black')
        except:
            pass
        
        self.visible = True
        
        # Start animation
        self._animate()
    
    def hide(self):
        """Hide the floating widget"""
        if self.window:
            self.window.destroy()
            self.window = None
            self.canvas = None
            self.visible = False
    
    def is_visible(self):
        """Check if widget is visible"""
        return self.visible and self.window is not None
    
    def set_state(self, state):
        """Set widget state (listening, processing, error)"""
        self.state = state
    
    def update_audio_level(self, level):
        """Update audio level for visualization"""
        self.audio_level = level
    
    def _animate(self):
        """Animate the widget"""
        if not self.visible or not self.canvas:
            return
        
        # Clear canvas
        self.canvas.delete('all')
        
        center = self.size / 2
        
        # Draw pulsing circles based on audio level
        if self.state == 'listening':
            # Base circle
            base_radius = 30
            self.canvas.create_oval(
                center - base_radius, center - base_radius,
                center + base_radius, center + base_radius,
                fill=self.current_theme['bg'],
                outline=''
            )
            
            # Pulsing rings based on audio level
            for i in range(3):
                phase = (self.animation_frame + i * 10) % 30
                pulse_radius = base_radius + 10 + (self.audio_level * 20) + phase
                alpha_val = int(255 * (1 - phase / 30) * (0.3 + self.audio_level * 0.7))
                
                if alpha_val > 10:
                    # Create pulsing effect
                    color = self.current_theme['pulse']
                    self.canvas.create_oval(
                        center - pulse_radius, center - pulse_radius,
                        center + pulse_radius, center + pulse_radius,
                        outline=color,
                        width=2
                    )
            
            # Microphone icon
            self._draw_microphone(center, center)
            
        elif self.state == 'processing':
            # Spinning loader
            for i in range(8):
                angle = (self.animation_frame * 10 + i * 45) % 360
                rad = math.radians(angle)
                x1 = center + math.cos(rad) * 25
                y1 = center + math.sin(rad) * 25
                x2 = center + math.cos(rad) * 40
                y2 = center + math.sin(rad) * 40
                
                alpha = int(255 * (i / 8))
                self.canvas.create_line(
                    x1, y1, x2, y2,
                    fill=self.current_theme['pulse'],
                    width=3
                )
            
            # Text
            self.canvas.create_text(
                center, center + 50,
                text="Processing...",
                fill=self.current_theme['text'],
                font=("Arial", 10)
            )
        
        # Increment animation frame
        self.animation_frame += 1
        
        # Schedule next frame
        if self.visible:
            self.window.after(50, self._animate)
    
    def _draw_microphone(self, x, y):
        """Draw microphone icon"""
        # Mic body (vertical capsule)
        self.canvas.create_oval(
            x - 8, y - 15,
            x + 8, y + 5,
            fill=self.current_theme['text'],
            outline=''
        )
        
        # Mic stand
        self.canvas.create_line(
            x, y + 5,
            x, y + 15,
            fill=self.current_theme['text'],
            width=2
        )
        
        # Mic base
        self.canvas.create_line(
            x - 8, y + 15,
            x + 8, y + 15,
            fill=self.current_theme['text'],
            width=2
        )
        
        # Sound waves (if audio detected)
        if self.audio_level > 0.1:
            for i in range(2):
                offset = 15 + i * 5
                wave_alpha = self.audio_level * (1 - i * 0.3)
                if wave_alpha > 0:
                    # Left wave
                    self.canvas.create_arc(
                        x - offset - 5, y - 10,
                        x - offset + 5, y,
                        start=290,
                        extent=140,
                        outline=self.current_theme['pulse'],
                        width=2,
                        style='arc'
                    )
                    # Right wave
                    self.canvas.create_arc(
                        x + offset - 5, y - 10,
                        x + offset + 5, y,
                        start=110,
                        extent=-140,
                        outline=self.current_theme['pulse'],
                        width=2,
                        style='arc'
                    )
    
    def destroy(self):
        """Destroy the widget"""
        self.hide()

