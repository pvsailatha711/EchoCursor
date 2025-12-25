#!/usr/bin/env python3
"""
EchoCursor - Interactive Demo
Demonstrates features without requiring full setup
"""

import tkinter as tk
from tkinter import ttk
import time


class EchoCursorDemo:
    """Interactive demo of EchoCursor features"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("EchoCursor - Interactive Demo")
        self.root.geometry("800x600")
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup demo UI"""
        # Header
        header = tk.Frame(self.root, bg="#FF6B35", height=100)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title = tk.Label(
            header,
            text="🎤 EchoCursor Demo",
            font=("Arial", 28, "bold"),
            bg="#FF6B35",
            fg="white"
        )
        title.pack(pady=25)
        
        # Main content
        main = tk.Frame(self.root, padx=20, pady=20)
        main.pack(fill=tk.BOTH, expand=True)
        
        # Demo text
        demo_text = tk.Text(main, wrap=tk.WORD, font=("Arial", 11), height=15)
        demo_text.pack(fill=tk.BOTH, expand=True, pady=10)
        
        demo_content = """
Welcome to EchoCursor! 🎤

This is an interactive demo showing how EchoCursor works.

HOW IT WORKS:
1. Press the activation hotkey (Ctrl+Shift+Space)
2. A floating microphone widget appears at your cursor
3. Speak naturally
4. Your words appear as text where you're typing!

TRY THE DEMOS BELOW:

Click the buttons below to see different features in action.
In the real application, these happen automatically as you speak!
        """
        
        demo_text.insert("1.0", demo_content)
        demo_text.config(state=tk.DISABLED, bg="#f5f5f5")
        
        # Demo buttons
        button_frame = tk.Frame(main)
        button_frame.pack(fill=tk.X, pady=10)
        
        demos = [
            ("🎤 Basic Transcription", self.demo_basic),
            ("✨ Voice Commands", self.demo_commands),
            ("💻 Developer Mode", self.demo_developer),
            ("🎨 Widget Animation", self.demo_widget),
        ]
        
        for i, (text, command) in enumerate(demos):
            btn = tk.Button(
                button_frame,
                text=text,
                command=command,
                font=("Arial", 10),
                bg="#4CAF50",
                fg="white",
                padx=15,
                pady=8,
                relief=tk.RAISED,
                borderwidth=2
            )
            btn.grid(row=i//2, column=i%2, padx=5, pady=5, sticky="ew")
        
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        
        # Output area
        output_label = tk.Label(main, text="Demo Output:", font=("Arial", 10, "bold"))
        output_label.pack(anchor=tk.W, pady=(10, 5))
        
        self.output_text = tk.Text(main, wrap=tk.WORD, font=("Arial", 10), height=8)
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
        # Info footer
        footer = tk.Label(
            self.root,
            text="This is a demo. Install EchoCursor to use real voice transcription!",
            font=("Arial", 9),
            bg="#f0f0f0",
            pady=10
        )
        footer.pack(fill=tk.X, side=tk.BOTTOM)
    
    def demo_basic(self):
        """Demonstrate basic transcription"""
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", "🎤 Simulating: 'Hello, this is a test of EchoCursor'\n\n")
        
        self.root.update()
        time.sleep(0.5)
        
        text = "Hello, this is a test of EchoCursor."
        self.output_text.insert(tk.END, "✅ Transcribed: ")
        
        # Simulate typing
        for char in text:
            self.output_text.insert(tk.END, char)
            self.root.update()
            time.sleep(0.05)
        
        self.output_text.insert(tk.END, "\n\n✨ Text automatically inserted at cursor position!")
    
    def demo_commands(self):
        """Demonstrate voice commands"""
        self.output_text.delete("1.0", tk.END)
        
        commands = [
            ("🎤 'This is a sentence comma and another one period'", 
             "This is a sentence, and another one."),
            ("🎤 'new paragraph This is a new paragraph'", 
             "\n\nThis is a new paragraph."),
            ("🎤 'question mark at the end'", 
             "Question mark at the end?"),
        ]
        
        for spoken, result in commands:
            self.output_text.insert(tk.END, f"{spoken}\n")
            self.output_text.insert(tk.END, f"✅ Result: {result}\n\n")
            self.root.update()
            time.sleep(0.8)
        
        self.output_text.insert(tk.END, "✨ Smart punctuation and formatting applied automatically!")
    
    def demo_developer(self):
        """Demonstrate developer mode"""
        self.output_text.delete("1.0", tk.END)
        
        code_examples = [
            ("🎤 'function hello world'", "function"),
            ("🎤 'if statement'", "if () {}"),
            ("🎤 'console log hello'", "console.log()"),
            ("🎤 'camel case hello world'", "helloWorld"),
            ("🎤 'snake case hello world'", "hello_world"),
        ]
        
        self.output_text.insert(tk.END, "💻 Developer Mode Active\n\n")
        
        for spoken, code in code_examples:
            self.output_text.insert(tk.END, f"{spoken}\n")
            self.output_text.insert(tk.END, f"✅ Code: {code}\n\n")
            self.root.update()
            time.sleep(0.8)
        
        self.output_text.insert(tk.END, "✨ Perfect for dictating code!")
    
    def demo_widget(self):
        """Demonstrate floating widget"""
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, "🎨 Floating Widget Demo\n\n")
        
        # Create demo widget
        widget = tk.Toplevel(self.root)
        widget.title("")
        widget.overrideredirect(True)
        widget.attributes('-topmost', True)
        widget.geometry("150x150+400+300")
        
        canvas = tk.Canvas(widget, width=150, height=150, bg='black', highlightthickness=0)
        canvas.pack()
        
        self.output_text.insert(tk.END, "✅ Widget appears at cursor position\n")
        self.output_text.insert(tk.END, "✅ Animated microphone icon\n")
        self.output_text.insert(tk.END, "✅ Real-time audio level visualization\n")
        self.output_text.insert(tk.END, "✅ Pulsing effects\n\n")
        
        # Animate
        for frame in range(30):
            canvas.delete('all')
            
            # Draw pulsing circle
            radius = 40 + (frame % 10) * 2
            canvas.create_oval(
                75 - radius, 75 - radius,
                75 + radius, 75 + radius,
                outline='#FF6B35',
                width=2
            )
            
            # Draw mic
            canvas.create_oval(67, 60, 83, 80, fill='white')
            canvas.create_line(75, 80, 75, 95, fill='white', width=2)
            canvas.create_line(65, 95, 85, 95, fill='white', width=2)
            
            widget.update()
            time.sleep(0.05)
        
        widget.destroy()
        self.output_text.insert(tk.END, "✨ Widget disappears after transcription!")
    
    def run(self):
        """Run the demo"""
        self.root.mainloop()


if __name__ == "__main__":
    print("=" * 60)
    print("EchoCursor - Interactive Demo")
    print("=" * 60)
    print("\nStarting demo application...")
    print("Click the demo buttons to see features in action!\n")
    
    demo = EchoCursorDemo()
    demo.run()

