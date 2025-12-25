"""
Voice Commands Processor Module
Processes special voice commands and formats text accordingly
"""

import re


class VoiceCommandProcessor:
    """Processes voice commands and smart formatting"""
    
    def __init__(self):
        # Voice command patterns
        self.commands = {
            'delete_last_word': [
                r'delete last word',
                r'remove last word',
                r'undo word'
            ],
            'delete_last_sentence': [
                r'delete last sentence',
                r'remove last sentence',
                r'undo sentence'
            ],
            'new_paragraph': [
                r'new paragraph',
                r'paragraph break'
            ],
            'new_line': [
                r'new line',
                r'line break'
            ],
            'undo': [
                r'undo that',
                r'undo last',
                r'never mind'
            ]
        }
        
        # Punctuation commands
        self.punctuation = {
            'comma': ',',
            'period': '.',
            'question mark': '?',
            'exclamation point': '!',
            'exclamation mark': '!',
            'colon': ':',
            'semicolon': ';',
            'quote': '"',
            'open quote': '"',
            'close quote': '"',
            'apostrophe': "'",
            'dash': '-',
            'hyphen': '-',
        }
        
        # Code-related patterns
        self.code_patterns = {
            'function': 'function',
            'if statement': 'if () {}',
            'for loop': 'for (let i = 0; i < ; i++) {}',
            'while loop': 'while () {}',
            'console log': 'console.log()',
            'print': 'print()',
            'return': 'return',
            'class': 'class',
            'def': 'def',
            'import': 'import',
        }
    
    def process(self, text):
        """
        Process text for voice commands and formatting
        
        Args:
            text: Raw transcribed text
            
        Returns:
            Processed text with commands applied
        """
        if not text:
            return text
        
        original_text = text.lower().strip()
        
        # Check for special commands that shouldn't produce text
        if self._is_control_command(original_text):
            # These commands are handled by the application
            # Return empty string to not insert any text
            return ""
        
        # Process text formatting
        processed = self._apply_formatting(text)
        
        # Apply smart punctuation
        processed = self._apply_smart_punctuation(processed)
        
        # Handle code patterns if in developer mode
        processed = self._apply_code_patterns(processed)
        
        return processed
    
    def _is_control_command(self, text):
        """Check if text is a control command"""
        text = text.lower().strip()
        
        # Check all command patterns
        for command_type, patterns in self.commands.items():
            for pattern in patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    return True
        
        return False
    
    def _apply_formatting(self, text):
        """Apply text formatting based on voice commands"""
        # Handle punctuation commands
        for phrase, punctuation in self.punctuation.items():
            # Replace spoken punctuation with actual punctuation
            pattern = r'\b' + re.escape(phrase) + r'\b'
            text = re.sub(pattern, punctuation, text, flags=re.IGNORECASE)
        
        # Capitalize after sentence endings
        text = self._capitalize_sentences(text)
        
        return text
    
    def _apply_smart_punctuation(self, text):
        """Add smart punctuation based on context"""
        # Add period at end if it's a complete sentence without punctuation
        if text and text[-1] not in '.!?,:;':
            # Check if it looks like a complete sentence
            words = text.split()
            if len(words) >= 3:  # Arbitrary threshold
                text += '.'
        
        return text
    
    def _capitalize_sentences(self, text):
        """Capitalize first letter of sentences"""
        if not text:
            return text
        
        # Capitalize first character
        if text[0].isalpha():
            text = text[0].upper() + text[1:]
        
        # Capitalize after sentence endings
        for punct in ['. ', '! ', '? ']:
            parts = text.split(punct)
            capitalized = []
            for i, part in enumerate(parts):
                if part and part[0].isalpha():
                    part = part[0].upper() + part[1:]
                capitalized.append(part)
            text = punct.join(capitalized)
        
        return text
    
    def _apply_code_patterns(self, text):
        """Apply code-specific patterns"""
        text_lower = text.lower()
        
        # Check for code patterns
        for phrase, code in self.code_patterns.items():
            if phrase in text_lower:
                text = re.sub(
                    r'\b' + re.escape(phrase) + r'\b',
                    code,
                    text,
                    flags=re.IGNORECASE
                )
        
        # Handle camel case conversion
        camel_match = re.search(r'camel case (.+)', text_lower)
        if camel_match:
            words = camel_match.group(1).split()
            camel_cased = words[0].lower() + ''.join(w.capitalize() for w in words[1:])
            text = re.sub(r'camel case .+', camel_cased, text, flags=re.IGNORECASE)
        
        # Handle snake case conversion
        snake_match = re.search(r'snake case (.+)', text_lower)
        if snake_match:
            words = snake_match.group(1).split()
            snake_cased = '_'.join(w.lower() for w in words)
            text = re.sub(r'snake case .+', snake_cased, text, flags=re.IGNORECASE)
        
        return text
    
    def is_delete_command(self, text):
        """Check if text contains delete command"""
        text_lower = text.lower()
        for pattern in self.commands['delete_last_word']:
            if re.search(pattern, text_lower):
                return 'word'
        for pattern in self.commands['delete_last_sentence']:
            if re.search(pattern, text_lower):
                return 'sentence'
        return None
    
    def is_undo_command(self, text):
        """Check if text is an undo command"""
        text_lower = text.lower()
        for pattern in self.commands['undo']:
            if re.search(pattern, text_lower):
                return True
        return False

