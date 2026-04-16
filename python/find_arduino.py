#!/usr/bin/env python3
"""
NeuroSec AI - Serial Port Finder
Helper script to find Arduino on all available serial ports
"""

import serial.tools.list_ports
import sys


def find_arduino():
    """Find and list all available serial ports"""
    
    print("\n" + "="*60)
    print("NeuroSec AI - Serial Port Finder")
    print("="*60 + "\n")
    
    ports = serial.tools.list_ports.comports()
    
    if not ports:
        print("✗ No serial ports found!")
        print("\nTroubleshooting:")
        print("  1. Connect Arduino via USB cable")
        print("  2. Check USB cable (try different port)")
        print("  3. Install CH340 driver (if using Arduino clone)")
        print("  4. Restart computer")
        return False
    
    print(f"Found {len(ports)} serial port(s):\n")
    
    arduino_ports = []
    
    for i, port in enumerate(ports, 1):
        port_name = port.device
        description = port.description
        
        # Try to identify Arduino
        is_arduino = "arduino" in description.lower() or \
                     "ch340" in description.lower() or \
                     "usb" in description.lower()
        
        marker = "← LIKELY ARDUINO" if is_arduino else ""
        print(f"{i}. {port_name}")
        print(f"   Description: {description}")
        print(f"   {marker}\n")
        
        if is_arduino:
            arduino_ports.append(port_name)
    
    if arduino_ports:
        print("="*60)
        print(f"Recommended port: {arduino_ports[0]}")
        print("Use this in the Python reader script")
        print("="*60)
        return True
    
    print("Could not automatically detect Arduino.")
    print("Try ports starting with /dev/cu.usbserial")
    return False


def test_connection(port_name, baudrate=9600):
    """Test if Arduino is responding on given port"""
    
    try:
        print(f"\nTesting connection on {port_name}...")
        ser = serial.Serial(port_name, baudrate, timeout=2)
        
        import time
        time.sleep(2)  # Wait for Arduino to initialize
        
        # Try to read data
        if ser.in_waiting:
            data = ser.readline().decode('utf-8', errors='ignore')
            print(f"✓ Data received: {data[:50]}...")
            ser.close()
            return True
        else:
            print("✗ No data received (Arduino may not be programmed)")
            ser.close()
            return False
    
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False


def main():
    """Main program"""
    
    try:
        import serial
    except ImportError:
        print("ERROR: pyserial not installed!")
        print("Install with: pip install pyserial")
        sys.exit(1)
    
    success = find_arduino()
    
    if success:
        test_port = input("\nTest connection on a port? (y/n): ").strip().lower()
        if test_port == 'y':
            port = input("Enter port name: ").strip()
            test_connection(port)


if __name__ == "__main__":
    main()
