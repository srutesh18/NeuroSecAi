#!/usr/bin/env python3
"""
NeuroSec AI - Real-time EEG Signal Reader
Reads bio-signal data from Arduino via Serial port
"""

import serial
import time
from datetime import datetime
import sys

class EEGReader:
    def __init__(self, port, baudrate=9600, timeout=1):
        """
        Initialize the EEG Reader
        
        Args:
            port (str): Serial port (e.g., '/dev/cu.usbserial-1410' on macOS)
            baudrate (int): Communication speed (default: 9600)
            timeout (int): Read timeout in seconds
        """
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self.ser = None
        self.is_running = False
    
    def connect(self):
        """Establish serial connection to Arduino"""
        try:
            self.ser = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=self.timeout
            )
            time.sleep(2)  # Wait for Arduino to initialize
            self.is_running = True
            print(f"✓ Connected to Arduino on {self.port}")
            return True
        except serial.SerialException as e:
            print(f"✗ Failed to connect: {e}")
            return False
    
    def disconnect(self):
        """Close serial connection"""
        if self.ser and self.ser.is_open:
            self.ser.close()
            self.is_running = False
            print("✓ Disconnected from Arduino")
    
    def read_signal(self):
        """
        Read and parse signal data from Arduino
        
        Returns:
            dict: {timestamp_ms, raw_value, voltage}
            None: If no valid data received
        """
        if not self.is_running or not self.ser.in_waiting:
            return None
        
        try:
            line = self.ser.readline().decode('utf-8').strip()
            if not line or line.startswith('==='):
                return None
            
            parts = line.split(',')
            if len(parts) == 3:
                return {
                    'timestamp_ms': int(parts[0]),
                    'raw_value': int(parts[1]),
                    'voltage': float(parts[2])
                }
        except (ValueError, UnicodeDecodeError):
            pass
        
        return None
    
    def start_streaming(self, duration=None):
        """
        Start reading and displaying signal data in real-time
        
        Args:
            duration (float): Duration in seconds (None for continuous)
        """
        if not self.connect():
            return
        
        print("\n" + "="*60)
        print("Live EEG Signal Stream")
        print("="*60)
        print(f"{'Time':<12} {'Timestamp (ms)':<16} {'Raw Value':<12} {'Voltage (V)':<12}")
        print("-"*60)
        
        start_time = time.time()
        try:
            while self.is_running:
                if duration and (time.time() - start_time) > duration:
                    break
                
                data = self.read_signal()
                if data:
                    current_time = datetime.now().strftime("%H:%M:%S")
                    print(f"{current_time:<12} {data['timestamp_ms']:<16} "
                          f"{data['raw_value']:<12} {data['voltage']:<12.3f}")
        
        except KeyboardInterrupt:
            print("\n\n✓ Recording stopped by user")
        
        finally:
            self.disconnect()


def list_serial_ports():
    """List available serial ports (attempted)"""
    import subprocess
    print("\nSearching for Arduino on serial ports...")
    try:
        # macOS command to list COM ports
        result = subprocess.run(['ls', '/dev/cu.*'], 
                              shell=True, 
                              capture_output=True, 
                              text=True)
        if result.stdout:
            print("Available serial ports:")
            for port in result.stdout.strip().split('\n'):
                if port:
                    print(f"  - {port}")
    except Exception as e:
        print(f"Could not list ports: {e}")


def main():
    """Main program"""
    print("\n╔══════════════════════════════════════════════════════════════╗")
    print("║           NeuroSec AI - Real-time EEG Reader                ║")
    print("╚══════════════════════════════════════════════════════════════╝\n")
    
    # Try to find Arduino automatically
    list_serial_ports()
    
    # Prompt user for port
    port = input("\nEnter Arduino serial port (e.g., /dev/cu.usbserial-1410): ").strip()
    
    if not port:
        print("✗ No port entered. Exiting.")
        return
    
    # Create reader and start streaming
    reader = EEGReader(port)
    
    # Run for specified duration or until interrupted
    try:
        reader.start_streaming()
    except Exception as e:
        print(f"✗ Error: {e}")


if __name__ == "__main__":
    main()
