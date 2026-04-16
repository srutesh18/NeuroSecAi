# NeuroSec AI - Quick Reference Guide

## 🚀 Quick Start

### First Time Setup (5 minutes)
```bash
# 1. Navigate to project
cd ~/NeuroSec_AI

# 2. Create Python environment (ONE TIME)
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies (ONE TIME)
pip install -r python/requirements.txt

# 4. Find your Arduino serial port
python3 python/find_arduino.py

# 5. Test with simulator first (NO hardware needed)
python3 python/signal_simulator.py
```

---

## 📁 File Structure

```
NeuroSec_AI/
├── arduino/
│   └── eeg_read.ino           ← Upload this to Arduino
├── python/
│   ├── eeg_serial_reader.py   ← Main program (read from Arduino)
│   ├── signal_simulator.py    ← Test program (no hardware)
│   ├── find_arduino.py        ← Find serial ports
│   └── requirements.txt       ← Python dependencies
├── data/                       ← Store CSV data here
└── README.md                   ← Full setup guide
```

---

## 🎯 Common Commands

### Find Arduino Port
```bash
python3 python/find_arduino.py
```

### Read Live Signal from Arduino
```bash
source venv/bin/activate
python3 python/eeg_serial_reader.py
```

### Test with Simulated Signal (No Hardware)
```bash
source venv/bin/activate
python3 python/signal_simulator.py
```

### Save Simulated Data to CSV
```bash
python3 python/signal_simulator.py
# When prompted, enter duration (e.g., 10 seconds)
# Answer 'y' to save CSV file
# Data saved to: simulated_eeg_data.csv
```

---

## 🔌 Arduino IDE Workflow

### 1. Connect Arduino
- USB cable to Mac
- Check Arduino LED is on

### 2. Open Arduino IDE
- Launch from Applications folder
- Go to Tools → Port → Select `/dev/cu.usbserial-xxxxx`

### 3. Open Code
- File → Open → `NeuroSec_AI/arduino/eeg_read.ino`

### 4. Upload
- Click Upload button (→ arrow)
- Wait for "Done uploading"

### 5. Verify
- Tools → Serial Monitor
- Set baud to 9600
- Should see data

---

## 🐍 Python Commands

### Activate Environment (Every Session)
```bash
cd ~/NeuroSec_AI
source venv/bin/activate
```

### Check Libraries
```bash
python3 -c "import serial, numpy, matplotlib; print('✓ All OK')"
```

### Run Serial Reader
```bash
python3 python/eeg_serial_reader.py
```

### Run Simulator
```bash
python3 python/signal_simulator.py
```

### Deactivate Environment
```bash
deactivate
```

---

## 🔧 Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| No serial port found | Reconnect USB, restart Arduino IDE, check CH340 driver |
| Arduino IDE won't find board | Reinstall driver: https://www.wch.cn/downloads |
| Python: "No module named serial" | Run: `pip install pyserial` |
| Port shows but Python can't connect | Wait 2 sec after Arduino plugged in |
| Erratic readings | Check circuit connections, move away from WiFi |
| Python "Permission denied" | Run: `sudo chmod 666 /dev/cu.usbserial-*` |

---

## 📊 Data Format

### Arduino Output (Serial Monitor)
```
timestamp(ms), raw_value(0-1023), voltage(0-5V)
123, 512, 2.5
134, 518, 2.53
145, 508, 2.48
```

### CSV Format (When Saved)
```csv
timestamp_ms,raw_value,voltage
123,512,2.5
134,518,2.53
145,508,2.48
```

---

## 📌 Pin Reference

### Arduino Uno
```
         ┌─────────┐
    5V  ─┤         ├─ GND
    GND ─┤   USB   ├─ ?
    USB ─┤   Port  ├─ ?
         │         │
    A0  ─┤ ANALOG  ├─ D13
    A1  ─┤ INPUTS  ├─ D12
         └─────────┘
```

### AD8232 Sensor
```
Pin         Connection
───────────────────────
Signal      → Arduino A0
GND         → Arduino GND
VCC (5V)    → Arduino 5V
LOD+ (opt)  → Arduino D2
LOD- (opt)  → Arduino D3
```

---

## 🎓 Learning Path

1. **Understand the Setup**
   - Read README.md (15 min)
   - Check file structure

2. **Run Simulator First** (No Hardware)
   ```bash
   python3 python/signal_simulator.py
   ```
   - Test Python environment
   - Verify libraries work
   - Understand data format

3. **Set Up Hardware**
   - Connect AD8232 to Arduino
   - Install Arduino IDE
   - Upload eeg_read.ino

4. **Read from Arduino**
   ```bash
   python3 python/eeg_serial_reader.py
   ```

5. **Extend Project**
   - Add signal filtering
   - Plot data in real-time
   - Detect anomalies

---

## 💡 Tips & Tricks

### Save Serial Data for Analysis
```python
# Modify eeg_serial_reader.py to add:
with open('data/eeg_session.csv', 'w') as f:
    f.write(f"{data['timestamp_ms']},{data['raw_value']},{data['voltage']}\n")
```

### Check Python Version
```bash
python3 --version
```

### Upgrade pip
```bash
pip install --upgrade pip
```

### List Installed Packages
```bash
pip list
```

### Test Serial Port Directly
```bash
python3 -m serial.tools.list_ports
```

---

## 🆘 Need Help?

1. **Arduino Issues**: https://www.arduino.cc/en/Guide
2. **Python/PySerial**: https://pyserial.readthedocs.io/
3. **Signal Processing**: https://scipy.org/
4. **AD8232 Details**: https://www.analog.com/en/products/ad8232.html

---

**Last Updated:** 2024
**Status:** Production Ready ✓
