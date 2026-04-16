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
        Read signal data from Arduino
        
        Returns:
            dict: {timestamp_ms, raw_value, voltage} or None
        """
        if not self.is_connected or not self.ser or not self.ser.in_waiting:
            return None
        
        try:
            line = self.ser.readline().decode('utf-8').strip()
            
            # Skip header lines
            if not line or line.startswith('===') or line.startswith('---'):
                return None
            
            # Parse CSV data
            parts = line.split(',')
            if len(parts) == 3:
                return {
                    'timestamp_ms': int(parts[0]),
                    'raw_value': int(parts[1]),
                    'voltage': float(parts[2])
                }
        
        except (ValueError, UnicodeDecodeError, AttributeError):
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
        Generate synthetic signal
        
        Args:
            manual_value (int): If provided, use this value (for slider)
        
        Returns:
            dict: {timestamp_ms, raw_value, voltage}
        """
        if manual_value is not None:
            # Use slider value directly
            raw_value = int(np.clip(manual_value, 0, 1023))
        else:
            # Generate synthetic signal (combinations of sine waves)
            t = self.time_index / 100.0  # Time in seconds
            
            # Simulate multiple frequency components
            theta = 100 * np.sin(2 * np.pi * 6 * t)      # 6 Hz
            alpha = 150 * np.sin(2 * np.pi * 10 * t)     # 10 Hz
            beta = 50 * np.sin(2 * np.pi * 20 * t)       # 20 Hz
            noise = np.random.normal(0, 30)              # Random noise
            
            # Combine signals and convert to ADC range
            signal = theta + alpha + beta + noise
            raw_value = int(np.clip(signal + self.base_value, 0, 1023))
        
        # Convert to voltage
        voltage = raw_value * (5.0 / 1023.0)
        
        self.time_index += 1
        
        return {
            'timestamp_ms': int(time.time() * 1000),
            'raw_value': raw_value,
            'voltage': voltage
        }
