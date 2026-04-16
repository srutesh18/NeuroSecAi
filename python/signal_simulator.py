#!/usr/bin/env python3
"""
NeuroSec AI - Signal Simulator
Simulates EEG signal data for testing without hardware
Useful for development and testing the Python reader
"""

import time
import numpy as np
from datetime import datetime


class SignalSimulator:
    """Simulates realistic EEG signal patterns"""
    
    def __init__(self, sampling_rate=100):
        """
        Initialize simulator
        
        Args:
            sampling_rate (int): Samples per second (Hz)
        """
        self.sampling_rate = sampling_rate
        self.sample_interval = 1.0 / sampling_rate
        self.sample_count = 0
        self.start_time = time.time()
    
    def generate_eeg_signal(self):
        """
        Generate realistic EEG-like signal
        Combines multiple frequency components (alpha, beta, theta bands)
        
        Returns:
            dict: {timestamp_ms, raw_value, voltage}
        """
        # Time elapsed in seconds
        t = (time.time() - self.start_time)
        
        # Simulate multiple EEG frequency components
        # Theta (4-8 Hz) - dominant at rest
        theta = 100 * np.sin(2 * np.pi * 6 * t)
        
        # Alpha (8-12 Hz) - relaxation
        alpha = 150 * np.sin(2 * np.pi * 10 * t)
        
        # Beta (12-30 Hz) - activity
        beta = 50 * np.sin(2 * np.pi * 20 * t)
        
        # Noise
        noise = np.random.normal(0, 30)
        
        # Combine signals
        signal = theta + alpha + beta + noise
        
        # Convert to ADC range (0-1023) with offset
        raw_value = int(np.clip(signal + 512, 0, 1023))
        
        # Convert to voltage (0-5V)
        voltage = raw_value * (5.0 / 1023.0)
        
        # Timestamp in milliseconds
        timestamp_ms = int(t * 1000)
        
        self.sample_count += 1
        
        return {
            'timestamp_ms': timestamp_ms,
            'raw_value': raw_value,
            'voltage': voltage
        }
    
    def stream_signal(self, duration=None, data_file=None):
        """
        Stream simulated signal data
        
        Args:
            duration (float): Stream duration in seconds (None for continuous)
            data_file (str): Optional file to save data (CSV format)
        """
        print("\n" + "="*60)
        print("Simulated EEG Signal Stream")
        print("="*60)
        print(f"Sampling Rate: {self.sampling_rate} Hz")
        print("-"*60)
        print(f"{'Time':<12} {'Timestamp (ms)':<16} {'Raw Value':<12} {'Voltage (V)':<12}")
        print("-"*60)
        
        # Optional file writer
        f = None
        if data_file:
            f = open(data_file, 'w')
            f.write('timestamp_ms,raw_value,voltage\n')
        
        start_time = time.time()
        try:
            while True:
                # Check duration
                if duration and (time.time() - start_time) > duration:
                    break
                
                # Generate signal
                data = self.generate_eeg_signal()
                
                # Display
                current_time = datetime.now().strftime("%H:%M:%S")
                print(f"{current_time:<12} {data['timestamp_ms']:<16} "
                      f"{data['raw_value']:<12} {data['voltage']:<12.3f}")
                
                # Save to file
                if f:
                    f.write(f"{data['timestamp_ms']},{data['raw_value']},{data['voltage']:.3f}\n")
                
                # Wait for next sample
                time.sleep(self.sample_interval)
        
        except KeyboardInterrupt:
            print("\n✓ Simulation stopped by user")
        
        finally:
            if f:
                f.close()
                print(f"\n✓ Data saved to {data_file}")


def main():
    """Main program"""
    print("\n╔══════════════════════════════════════════════════════════════╗")
    print("║         NeuroSec AI - Signal Simulator (Test Mode)          ║")
    print("╚══════════════════════════════════════════════════════════════╝\n")
    
    print("This simulator generates synthetic EEG-like signals")
    print("for testing without physical hardware.\n")
    
    # Duration input
    duration_input = input("Stream duration in seconds (press Enter for continuous): ").strip()
    duration = float(duration_input) if duration_input else None
    
    # File save option
    save_file = input("Save data to CSV file? (y/n): ").strip().lower()
    data_file = "simulated_eeg_data.csv" if save_file == 'y' else None
    
    # Create simulator and stream
    simulator = SignalSimulator(sampling_rate=100)
    simulator.stream_signal(duration=duration, data_file=data_file)


if __name__ == "__main__":
    main()
