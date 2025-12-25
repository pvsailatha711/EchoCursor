"""
Configuration Manager Module
Manages application settings and configuration persistence
"""

import json
import os
from pathlib import Path


class ConfigManager:
    """Manages application configuration"""
    
    def __init__(self):
        # Config file location
        self.config_dir = Path.home() / '.echocursor'
        self.config_file = self.config_dir / 'config.json'
        
        # Default configuration
        self.defaults = {
            'hotkey': 'ctrl+shift+space',
            'theme': 'default',
            'model_size': 'base',
            'language': 'auto',
            'auto_punctuation': True,
            'developer_mode': False,
            'clipboard_integration': True,
            'silence_threshold': 500,
            'silence_duration': 1.5,
            'window_position': None,
        }
        
        # Load or create config
        self.config = self.load_config()
    
    def load_config(self):
        """Load configuration from file"""
        try:
            # Create config directory if it doesn't exist
            self.config_dir.mkdir(parents=True, exist_ok=True)
            
            # Load config file if it exists
            if self.config_file.exists():
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                
                # Merge with defaults (in case new settings were added)
                for key, value in self.defaults.items():
                    if key not in config:
                        config[key] = value
                
                print(f"✅ Configuration loaded from {self.config_file}")
                return config
            else:
                # Create new config with defaults
                print(f"📝 Creating new configuration at {self.config_file}")
                self.save_config(self.defaults)
                return self.defaults.copy()
                
        except Exception as e:
            print(f"❌ Error loading config: {e}")
            return self.defaults.copy()
    
    def save_config(self, config=None):
        """Save configuration to file"""
        try:
            if config is None:
                config = self.config
            
            # Ensure config directory exists
            self.config_dir.mkdir(parents=True, exist_ok=True)
            
            # Write config file
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=2)
            
            print(f"✅ Configuration saved to {self.config_file}")
            return True
            
        except Exception as e:
            print(f"❌ Error saving config: {e}")
            return False
    
    def get(self, key, default=None):
        """Get a configuration value"""
        return self.config.get(key, default)
    
    def set(self, key, value):
        """Set a configuration value"""
        self.config[key] = value
        self.save_config()
    
    def reset_to_defaults(self):
        """Reset configuration to defaults"""
        self.config = self.defaults.copy()
        self.save_config()
        print("✅ Configuration reset to defaults")
    
    def get_all(self):
        """Get all configuration values"""
        return self.config.copy()

