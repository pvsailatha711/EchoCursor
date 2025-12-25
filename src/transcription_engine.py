"""
Transcription Engine Module
Handles speech-to-text conversion using Faster-Whisper (local processing)
"""

import os
import io
import wave
import numpy as np
from faster_whisper import WhisperModel
import tempfile


class TranscriptionEngine:
    """Converts audio to text using Faster-Whisper"""
    
    def __init__(self, config):
        self.config = config
        self.model = None
        self.model_size = config.get('model_size', 'base')
        self.language = config.get('language', 'auto')
        
        # Initialize model lazily
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize the Whisper model"""
        try:
            print(f"🔄 Loading Whisper model ({self.model_size})...")
            
            # Available models: tiny, base, small, medium, large
            # base is a good balance between speed and accuracy
            self.model = WhisperModel(
                self.model_size,
                device="cpu",
                compute_type="int8"
            )
            
            print("✅ Whisper model loaded successfully!")
            
        except Exception as e:
            print(f"❌ Error loading Whisper model: {e}")
            print("📥 The model will be downloaded on first use")
            # Model will be downloaded automatically on first transcription
    
    def transcribe(self, audio_data, sample_rate=16000):
        """
        Transcribe audio data to text
        
        Args:
            audio_data: Raw audio bytes (PCM)
            sample_rate: Audio sample rate (default 16000 Hz)
            
        Returns:
            Transcribed text string
        """
        try:
            # Convert raw audio to numpy array
            audio_array = np.frombuffer(audio_data, dtype=np.int16)
            
            # Convert to float32 and normalize to [-1, 1]
            audio_float = audio_array.astype(np.float32) / 32768.0
            
            # Transcribe
            print("🔄 Transcribing audio...")
            
            # Determine language parameter
            language_param = None if self.language == 'auto' else self.language
            
            segments, info = self.model.transcribe(
                audio_float,
                language=language_param,
                beam_size=5,
                best_of=5,
                temperature=0.0,
                vad_filter=True,  # Voice activity detection
                vad_parameters=dict(
                    min_silence_duration_ms=500
                )
            )
            
            # Collect transcribed text
            text_parts = []
            for segment in segments:
                text_parts.append(segment.text)
            
            # Combine all segments
            full_text = ' '.join(text_parts).strip()
            
            # Detect language if auto
            if language_param is None and info.language:
                print(f"🌍 Detected language: {info.language}")
            
            print(f"✅ Transcription complete: '{full_text}'")
            
            return full_text
            
        except Exception as e:
            print(f"❌ Transcription error: {e}")
            import traceback
            traceback.print_exc()
            return ""
    
    def transcribe_file(self, audio_file_path):
        """
        Transcribe audio from a file
        
        Args:
            audio_file_path: Path to audio file (WAV, MP3, etc.)
            
        Returns:
            Transcribed text string
        """
        try:
            segments, info = self.model.transcribe(
                audio_file_path,
                language=None if self.language == 'auto' else self.language,
                beam_size=5
            )
            
            text_parts = [segment.text for segment in segments]
            full_text = ' '.join(text_parts).strip()
            
            return full_text
            
        except Exception as e:
            print(f"Transcription error: {e}")
            return ""
    
    def set_language(self, language):
        """
        Set transcription language
        
        Args:
            language: Language code (e.g., 'en', 'es', 'fr') or 'auto'
        """
        self.language = language
        self.config.set('language', language)
    
    def set_model_size(self, model_size):
        """
        Change model size
        
        Args:
            model_size: 'tiny', 'base', 'small', 'medium', or 'large'
        """
        if model_size != self.model_size:
            self.model_size = model_size
            self.config.set('model_size', model_size)
            self._initialize_model()
    
    def get_supported_languages(self):
        """Get list of supported languages"""
        return [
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
            ('ar', 'Arabic'),
            ('hi', 'Hindi'),
        ]

