"""
Audio Recording Module
Handles microphone input and audio capture with silence detection
"""

import pyaudio
import numpy as np
import wave
import io
import time
from collections import deque


class AudioRecorder:
    """Records audio from microphone with automatic silence detection"""
    
    def __init__(self, sample_rate=16000, channels=1, chunk_size=1024):
        self.sample_rate = sample_rate
        self.channels = channels
        self.chunk_size = chunk_size
        self.format = pyaudio.paInt16
        
        # Silence detection parameters
        self.silence_threshold = 500  # Amplitude threshold
        self.silence_duration = 1.5   # Seconds of silence to stop
        self.min_recording_duration = 0.5  # Minimum recording time
        
        # Initialize PyAudio
        self.audio = pyaudio.PyAudio()
        
    def get_audio_devices(self):
        """Get list of available audio input devices"""
        devices = []
        for i in range(self.audio.get_device_count()):
            dev_info = self.audio.get_device_info_by_index(i)
            if dev_info['maxInputChannels'] > 0:
                devices.append({
                    'index': i,
                    'name': dev_info['name'],
                    'channels': dev_info['maxInputChannels']
                })
        return devices
    
    def record_until_silence(self, callback=None):
        """
        Record audio until silence is detected
        
        Args:
            callback: Optional callback function to report audio levels
            
        Returns:
            Audio data as bytes
        """
        stream = None
        frames = []
        
        try:
            # Open audio stream
            stream = self.audio.open(
                format=self.format,
                channels=self.channels,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.chunk_size
            )
            
            print("🎤 Recording started...")
            
            silence_chunks = 0
            silence_threshold_chunks = int(
                self.silence_duration * self.sample_rate / self.chunk_size
            )
            min_chunks = int(
                self.min_recording_duration * self.sample_rate / self.chunk_size
            )
            
            chunk_count = 0
            
            while True:
                # Read audio chunk
                data = stream.read(self.chunk_size, exception_on_overflow=False)
                frames.append(data)
                chunk_count += 1
                
                # Convert to numpy array for analysis
                audio_array = np.frombuffer(data, dtype=np.int16)
                amplitude = np.abs(audio_array).mean()
                
                # Report audio level to callback
                if callback:
                    # Normalize to 0-1 range
                    level = min(amplitude / 2000, 1.0)
                    callback(level)
                
                # Check for silence
                if amplitude < self.silence_threshold:
                    silence_chunks += 1
                else:
                    silence_chunks = 0
                
                # Stop if silence detected and minimum duration met
                if silence_chunks >= silence_threshold_chunks and chunk_count >= min_chunks:
                    print("🔇 Silence detected, stopping recording")
                    break
                
                # Safety timeout (30 seconds max)
                if chunk_count > (30 * self.sample_rate / self.chunk_size):
                    print("⏱️ Maximum recording time reached")
                    break
            
            # Convert frames to bytes
            audio_data = b''.join(frames)
            
            print(f"✅ Recording complete: {len(audio_data)} bytes")
            return audio_data
            
        except Exception as e:
            print(f"❌ Recording error: {e}")
            return None
            
        finally:
            if stream:
                stream.stop_stream()
                stream.close()
    
    def record_duration(self, duration_seconds):
        """
        Record audio for a specific duration
        
        Args:
            duration_seconds: Recording duration in seconds
            
        Returns:
            Audio data as bytes
        """
        stream = None
        frames = []
        
        try:
            stream = self.audio.open(
                format=self.format,
                channels=self.channels,
                rate=self.sample_rate,
                input=True,
                frames_per_buffer=self.chunk_size
            )
            
            chunks_to_record = int(self.sample_rate * duration_seconds / self.chunk_size)
            
            for _ in range(chunks_to_record):
                data = stream.read(self.chunk_size, exception_on_overflow=False)
                frames.append(data)
            
            audio_data = b''.join(frames)
            return audio_data
            
        except Exception as e:
            print(f"Recording error: {e}")
            return None
            
        finally:
            if stream:
                stream.stop_stream()
                stream.close()
    
    def save_to_wav(self, audio_data, filename):
        """Save audio data to WAV file"""
        try:
            with wave.open(filename, 'wb') as wav_file:
                wav_file.setnchannels(self.channels)
                wav_file.setsampwidth(self.audio.get_sample_size(self.format))
                wav_file.setframerate(self.sample_rate)
                wav_file.writeframes(audio_data)
            return True
        except Exception as e:
            print(f"Error saving WAV: {e}")
            return False
    
    def cleanup(self):
        """Clean up audio resources"""
        if self.audio:
            self.audio.terminate()
    
    def __del__(self):
        """Destructor to ensure cleanup"""
        self.cleanup()

