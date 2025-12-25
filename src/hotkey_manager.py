"""
Hotkey Manager Module
Manages global hotkeys for application activation
"""

from pynput import keyboard
import threading


class HotkeyManager:
    """Manages global hotkeys"""
    
    def __init__(self, hotkey_combination, callback):
        """
        Initialize hotkey manager
        
        Args:
            hotkey_combination: String like 'ctrl+shift+space'
            callback: Function to call when hotkey is pressed
        """
        self.hotkey_combination = hotkey_combination
        self.callback = callback
        self.listener = None
        self.is_running = False
        
        # Parse hotkey combination
        self.modifiers, self.key = self._parse_hotkey(hotkey_combination)
        
        # Track pressed keys
        self.current_keys = set()
    
    def _parse_hotkey(self, hotkey_str):
        """Parse hotkey string into modifiers and key"""
        parts = hotkey_str.lower().split('+')
        
        modifiers = set()
        key = None
        
        for part in parts:
            part = part.strip()
            if part in ['ctrl', 'control']:
                modifiers.add(keyboard.Key.ctrl_l)
                modifiers.add(keyboard.Key.ctrl_r)
            elif part in ['shift']:
                modifiers.add(keyboard.Key.shift_l)
                modifiers.add(keyboard.Key.shift_r)
            elif part in ['alt']:
                modifiers.add(keyboard.Key.alt_l)
                modifiers.add(keyboard.Key.alt_r)
            elif part in ['cmd', 'super', 'win']:
                modifiers.add(keyboard.Key.cmd)
            elif part == 'space':
                key = keyboard.Key.space
            else:
                # Regular key
                try:
                    key = keyboard.KeyCode.from_char(part)
                except:
                    key = part
        
        return modifiers, key
    
    def _on_press(self, key):
        """Handle key press"""
        try:
            self.current_keys.add(key)
            
            # Check if hotkey combination is pressed
            if self._is_hotkey_pressed():
                # Call callback in separate thread to avoid blocking
                threading.Thread(target=self.callback, daemon=True).start()
                
        except Exception as e:
            print(f"Hotkey press error: {e}")
    
    def _on_release(self, key):
        """Handle key release"""
        try:
            if key in self.current_keys:
                self.current_keys.remove(key)
        except:
            pass
    
    def _is_hotkey_pressed(self):
        """Check if the hotkey combination is currently pressed"""
        # Check if any required modifier is pressed
        modifier_pressed = False
        for mod in self.modifiers:
            if mod in self.current_keys:
                modifier_pressed = True
                break
        
        # Check if the main key is pressed
        key_pressed = self.key in self.current_keys
        
        # Both conditions must be true
        return modifier_pressed and key_pressed
    
    def start(self):
        """Start listening for hotkeys"""
        if self.is_running:
            return
        
        self.is_running = True
        
        # Create and start listener
        self.listener = keyboard.Listener(
            on_press=self._on_press,
            on_release=self._on_release
        )
        self.listener.start()
        
        print(f"⌨️  Hotkey listener started: {self.hotkey_combination}")
    
    def stop(self):
        """Stop listening for hotkeys"""
        if not self.is_running:
            return
        
        self.is_running = False
        
        if self.listener:
            self.listener.stop()
            self.listener = None
        
        print("⌨️  Hotkey listener stopped")
    
    def change_hotkey(self, new_hotkey):
        """Change the hotkey combination"""
        was_running = self.is_running
        
        if was_running:
            self.stop()
        
        self.hotkey_combination = new_hotkey
        self.modifiers, self.key = self._parse_hotkey(new_hotkey)
        
        if was_running:
            self.start()

