"""
NeuroSec AI - Arduino Signal Reader Module
Handles real-time data reading from Arduino or simulation
"""

import serial
import time
import numpy as np
from typing import Optional, Dict, Tuple


class ArduinoReader:
    """Reads bio-signal data from Arduino via serial port"""
    
    def __init__(self, port: str = None, baudrate: int = 9600, timeout: float = 1.0):
        """
        Initialize Arduino reader
        
        Args:
            port (str): Serial port name (e.g., '/dev/cu.usbserial-1410')
            baudrate (int): Serial communication speed
            timeout (float): Read timeout in seconds
        """
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self.ser = None
        self.is_connected = False
    
    def connect(self) -> bool:
        """
        Establish serial connection to Arduino
        
        Returns:
            bool: True if connected, False otherwise
        """
        try:
            if not self.port:
                return False
            
            self.ser = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=self.timeout
            )
            time.sleep(2)  # Wait for Arduino to initialize
            self.is_connected = True
            return True
        
        except serial.SerialException as e:
            print(f"Arduino Connection Error: {e}")
            self.is_connected = False
            return False
    
    def disconnect(self):
        """Close serial connection"""
        if self.ser and self.ser.is_open:
            self.ser.close()
            self.is_connected = False
    
    def read_data(self) -> Optional[Dict]:
        """
        Read signal data from Arduino (EEG format with signal metrics - no BPM)
        
        Returns:
            dict: {timestamp_ms, raw_value, voltage, signal_quality, lead_off, min_val, avg_val, max_val} or None
        """
        if not self.is_connected or not self.ser or not self.ser.in_waiting:
            return None
        
        try:
            line = self.ser.readline().decode('utf-8').strip()
            
            # Skip header lines
            if not line or line.startswith('===') or line.startswith('---') or line.startswith('Features'):
                return None
            
            # Skip calibration/status messages
            if '---' in line or 'Calibrating' in line or 'Baseline' in line or 'Format' in line:
                return None
            
            # Parse CSV data (8 fields: timestamp, signal, voltage, quality, leadoff, min, avg, max)
            parts = line.split(',')
            
            # Handle 8-field EEG format
            if len(parts) >= 8:
                data = {
                    'timestamp_ms': int(parts[0]),
                    'raw_value': int(parts[1]),
                    'voltage': float(parts[2]),
                    'signal_quality': int(parts[3]),  # 0 = bad, 1 = good
                    'lead_off': int(parts[4]),        # 0 = good, 1 = bad
                    'min_value': int(parts[5]),       # Minimum signal value
                    'avg_value': int(parts[6]),       # Average signal value
                    'max_value': int(parts[7])        # Maximum signal value
                }
                return data
            # Handle older 3-field format (backward compatibility)
            elif len(parts) >= 3:
                data = {
                    'timestamp_ms': int(parts[0]),
                    'raw_value': int(parts[1]),
                    'voltage': float(parts[2]),
                    'signal_quality': 1,
                    'lead_off': 0,
                    'min_value': 0,
                    'avg_value': int(parts[1]),
                    'max_value': 1023
                }
                return data
        
        except (ValueError, UnicodeDecodeError, AttributeError, IndexError):
            pass
        
        return None
    
    def get_status(self) -> str:
        """Get connection status"""
        if self.is_connected:
            return f"🟢 Connected to {self.port}"
        else:
            return "🔴 Not Connected"


class SignalSimulator:
    """Generates synthetic bio-signal data for testing"""
    
    def __init__(self, base_value: int = 512):
        """
        Initialize simulator
        
        Args:
            base_value (int): Center value for signal (0-1023)
        """
        self.base_value = base_value
        self.time_index = 0
    
    def generate_signal(self, manual_value: Optional[int] = None) -> Dict:
        """
        Generate synthetic EEG signal with metrics (8-field format, no BPM)
        
        Args:
            manual_value (int): If provided, use this value (for slider)
        
        Returns:
            dict: {timestamp_ms, raw_value, voltage, signal_quality, lead_off, min_val, avg_val, max_val}
        """
        if manual_value is not None:
            # Use slider value with variation
            variation = np.random.randint(-50, 51)
            raw_value = int(np.clip(manual_value + variation, 0, 1023))
        else:
            # Generate synthetic signal (combinations of sine waves - EEG frequencies)
            t = self.time_index / 100.0  # Time in seconds
            
            # Simulate multiple frequency components
            theta = 120 * np.sin(2 * np.pi * 4 * t)       # 4 Hz - Theta waves
            alpha = 180 * np.sin(2 * np.pi * 8 * t + np.random.uniform(0, 2*np.pi))  # 8 Hz - Alpha waves
            beta = 80 * np.sin(2 * np.pi * 15 * t)        # 15 Hz - Beta waves
            noise = np.random.normal(0, 50)               # Random noise
            random_spike = np.random.randint(-30, 31)     # Random spikes
            
            # Combine signals and convert to ADC range
            signal = theta + alpha + beta + noise + random_spike
            raw_value = int(np.clip(signal + self.base_value, 0, 1023))
        
        # Convert to voltage
        voltage = raw_value * (3.3 / 1023.0)  # 3.3V reference for AD8232
        
        # Simulate signal quality
        signal_quality = 1 if 300 < raw_value < 900 else 0  # Good if in healthy range
        
        # Simulate lead-off detection (rarely disconnected)
        lead_off = 1 if np.random.random() < 0.05 else 0
        
        # Simulate min/avg/max (in real implementation, tracked by Arduino)
        min_val = max(0, raw_value - np.random.randint(0, 100))
        avg_val = raw_value
        max_val = min(1023, raw_value + np.random.randint(0, 100))
        
        self.time_index += 1
        
        return {
            'timestamp_ms': int(time.time() * 1000),
            'raw_value': raw_value,
            'voltage': voltage,
            'signal_quality': signal_quality,
            'lead_off': lead_off,
            'min_value': int(min_val),
            'avg_value': int(avg_val),
            'max_value': int(max_val)
        }
