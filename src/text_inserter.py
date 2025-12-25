"""
Text Inserter Module
Inserts transcribed text at the cursor position using keyboard simulation
"""

import pyautogui
import pyperclip
import time


class TextInserter:
    """Inserts text at current cursor position"""
    
    def __init__(self):
        # Set pyautogui settings
        pyautogui.PAUSE = 0.01  # Small pause between actions
        pyautogui.FAILSAFE = True  # Move mouse to corner to abort
    
    def insert_text(self, text):
        """
        Insert text at current cursor position
        
        Args:
            text: Text string to insert
        """
        if not text:
            return
        
        try:
            # Method 1: Use clipboard for reliable insertion
            # This works better with special characters and long text
            
            # Save current clipboard content
            original_clipboard = pyperclip.paste()
            
            # Copy text to clipboard
            pyperclip.copy(text)
            
            # Small delay to ensure clipboard is updated
            time.sleep(0.05)
            
            # Paste using Ctrl+V
            pyautogui.hotkey('ctrl', 'v')
            
            # Wait for paste to complete
            time.sleep(0.1)
            
            # Restore original clipboard (optional, commented out to keep transcription in clipboard)
            # pyperclip.copy(original_clipboard)
            
            print(f"✅ Inserted text: {text[:50]}...")
            
        except Exception as e:
            print(f"❌ Error inserting text: {e}")
            # Fallback: try typing directly
            try:
                pyautogui.write(text, interval=0.01)
            except:
                print("❌ Fallback typing also failed")
    
    def insert_text_typing(self, text):
        """
        Insert text by simulating typing (alternative method)
        
        Args:
            text: Text string to type
        """
        try:
            pyautogui.write(text, interval=0.01)
            print(f"✅ Typed text: {text[:50]}...")
        except Exception as e:
            print(f"❌ Error typing text: {e}")
    
    def delete_last_word(self):
        """Delete the last word typed"""
        try:
            # Ctrl+Backspace deletes last word in most applications
            pyautogui.hotkey('ctrl', 'backspace')
            print("✅ Deleted last word")
        except Exception as e:
            print(f"❌ Error deleting word: {e}")
    
    def delete_last_sentence(self):
        """Delete the last sentence (approximate)"""
        try:
            # Select backward until period and delete
            # This is approximate - actual implementation may vary
            for _ in range(100):  # Max 100 characters back
                pyautogui.press('backspace')
                time.sleep(0.01)
            print("✅ Deleted last sentence")
        except Exception as e:
            print(f"❌ Error deleting sentence: {e}")
    
    def insert_newline(self):
        """Insert a newline"""
        try:
            pyautogui.press('enter')
        except Exception as e:
            print(f"❌ Error inserting newline: {e}")
    
    def insert_paragraph_break(self):
        """Insert a paragraph break (two newlines)"""
        try:
            pyautogui.press('enter')
            pyautogui.press('enter')
        except Exception as e:
            print(f"❌ Error inserting paragraph: {e}")

