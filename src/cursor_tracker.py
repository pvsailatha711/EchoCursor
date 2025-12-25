"""
Cursor Tracker Module
Tracks the position of the text cursor or mouse cursor
"""

from pynput import mouse
import pyautogui


class CursorTracker:
    """Tracks cursor position for widget placement"""
    
    def __init__(self):
        self.last_position = (0, 0)
        self.mouse_controller = mouse.Controller()
    
    def get_cursor_position(self):
        """
        Get current cursor position
        
        Returns:
            Tuple (x, y) of cursor position
        """
        try:
            # Get mouse position using pyautogui (more reliable cross-platform)
            position = pyautogui.position()
            self.last_position = (position.x, position.y)
            return self.last_position
            
        except Exception as e:
            print(f"Error getting cursor position: {e}")
            # Fallback to last known position
            return self.last_position
    
    def get_screen_size(self):
        """Get screen dimensions"""
        try:
            size = pyautogui.size()
            return (size.width, size.height)
        except Exception as e:
            print(f"Error getting screen size: {e}")
            return (1920, 1080)  # Default fallback
    
    def adjust_widget_position(self, position, widget_width, widget_height):
        """
        Adjust widget position to stay within screen bounds
        
        Args:
            position: Tuple (x, y) of desired position
            widget_width: Width of widget
            widget_height: Height of widget
            
        Returns:
            Adjusted position tuple (x, y)
        """
        x, y = position
        screen_width, screen_height = self.get_screen_size()
        
        # Adjust X to keep widget on screen
        if x + widget_width > screen_width:
            x = screen_width - widget_width - 10
        if x < 0:
            x = 10
        
        # Adjust Y to keep widget on screen
        if y + widget_height > screen_height:
            y = screen_height - widget_height - 10
        if y < 0:
            y = 10
        
        return (x, y)

