# NeuroSec AI - Complete Setup Guide

A beginner-friendly project for reading bio-signals using Arduino and Python.

## 📋 Table of Contents
1. [Hardware Setup](#hardware-setup)
2. [Arduino IDE Installation](#arduino-ide-installation)
3. [Arduino Configuration](#arduino-configuration)
4. [Arduino Code Upload](#arduino-code-upload)
5. [Python Environment Setup](#python-environment-setup)
6. [Running the Project](#running-the-project)
7. [Troubleshooting](#troubleshooting)

---

## 🔧 Hardware Setup

### Circuit Connection: AD8232 → Arduino Uno

```
AD8232 Sensor Pins          Arduino Uno Pins
─────────────────          ─────────────────
Output (Signal)     →       A0 (Analog Input)
GND                 →       GND
VCC (Power)         →       5V
(Optional) LOD+     →       Pin 2
(Optional) LOD-     →       Pin 3
```

### Steps:
1. **Position your Arduino Uno** on a stable surface
2. **Connect the AD8232**:
   - Signal wire to **Analog Pin A0**
   - GND wire to **GND pin**
   - VCC wire to **5V pin**
3. **Connect Arduino to Computer** via USB cable
4. **Check connection**: LED on Arduino should light up

---

## 💾 Arduino IDE Installation

### macOS (Your System)

#### Step 1: Download Arduino IDE
- Visit: https://www.arduino.cc/en/software
- Click **Download** for macOS
- Choose your Mac version (Intel or Apple Silicon)
- File size: ~600 MB

#### Step 2: Install
1. Open **Downloads** folder
2. Find `Arduino.app` file
3. Drag it to **Applications** folder
4. Wait for copy to complete (~5-10 minutes)

#### Step 3: Launch Arduino IDE
1. Open **Applications** → **Arduino**
2. Click **Open** if security prompt appears
3. Wait for IDE to fully load

---

## ⚙️ Arduino IDE Configuration

### Step 1: Install CH340 Driver (USB Chip)
Most Arduino clones use CH340 chip. macOS may need driver:

1. Download: https://www.wch.cn/downloads/ch341ser_mac_zip.html
2. Extract ZIP file
3. Run the **CH341SER_MAC.pkg** installer
4. Follow prompts and restart computer

**Alternative for Apple Silicon Macs:**
https://github.com/WCHSoftware/ch341ser_mac

### Step 2: Select Board

1. In Arduino IDE, go to **Tools** menu
2. Select **Board** → **Arduino AVR Boards** → **Arduino Uno**

### Step 3: Select Serial Port

1. Go to **Tools** → **Port**
2. Look for `/dev/cu.usbserial-xxxxx` or `/dev/cu.usbserial-0001`
   - Name varies based on your USB cable
   - If multiple, try each one
3. Click to select it

**If no port appears:**
- Reconnect USB cable
- Try different USB port on Mac
- Restart Arduino IDE
- Verify CH340 driver installed

### Step 4: Select Baud Rate

1. Go to **Tools** → **Serial Monitor**
2. Bottom right corner: Set to **9600 baud** (important!)

---

## 📤 Arduino Code Upload

### Step 1: Open the Code
1. Open Arduino IDE
2. **File** → **Open**
3. Navigate to: `NeuroSec_AI/arduino/eeg_read.ino`

### Step 2: Verify Code
1. Click **Verify** button (✓ checkmark icon) at top
2. Wait for: `Compilation complete` message
3. Should show: `Sketch uses X bytes of program storage space`

### Step 3: Upload Code
1. Click **Upload** button (→ arrow icon)
2. Watch message box at bottom:
   - Shows: `Uploading...`
   - Then: `Done uploading` (Success!)
   - May take 10-20 seconds

### Step 4: Verify Reading
1. **Tools** → **Serial Monitor**
2. Set baud rate to **9600** (bottom right)
3. Should see:
   ```
   === NeuroSec AI - EEG Signal Reader ===
   Sampling Rate: ~100 Hz
   Starting signal acquisition...
   ---
   123,512,2.5
   134,518,2.53
   145,508,2.48
   ...
   ```

**Format:** `timestamp(ms), raw_value(0-1023), voltage(0-5V)`

---

## 🐍 Python Environment Setup

### Step 1: Check Python Installation

Open Terminal and run:
```bash
python3 --version
```

**Expected:** `Python 3.8+`

If error or not installed:
- https://www.python.org/downloads/

### Step 2: Create Virtual Environment (Recommended)

Navigate to project folder:
```bash
cd ~/NeuroSec_AI
```

Create virtual environment:
```bash
python3 -m venv venv
```

Activate it:
```bash
source venv/bin/activate
```

You should see `(venv)` in your terminal now.

### Step 3: Install Dependencies

Run:
```bash
pip install -r python/requirements.txt
```

**What installs:**
- `pyserial` - Serial communication
- `numpy` - Numerical calculations
- `matplotlib` - Plotting graphs
- `scipy` - Signal processing
- `pandas` - Data analysis

**Verify installation:**
```bash
python3 -c "import serial; print('✓ pyserial OK')"
python3 -c "import numpy; print('✓ numpy OK')"
```

---

## ▶️ Running the Project

### Option 1: Live Reading from Arduino (With Hardware)

1. **Connect Arduino to Mac via USB**
2. Open Terminal
3. Navigate to project:
   ```bash
   cd ~/NeuroSec_AI
   source venv/bin/activate  # Activate virtual environment
   ```
4. Run reader:
   ```bash
   python3 python/eeg_serial_reader.py
   ```
5. Enter serial port when prompted (e.g., `/dev/cu.usbserial-1410`)
6. Watch live signal stream!

**Output example:**
```
============================================================
Live EEG Signal Stream
============================================================
Time         Timestamp (ms)    Raw Value    Voltage (V)
------------------------------------------------------------
14:23:45     1234              512          2.5
14:23:46     1244              516          2.53
14:23:47     1254              508          2.48
```

Press **Ctrl+C** to stop.

### Option 2: Test with Signal Simulator (No Hardware Needed)

Great for testing Python environment!

```bash
cd ~/NeuroSec_AI
source venv/bin/activate
python3 python/signal_simulator.py
```

**Features:**
- Generates synthetic EEG patterns
- Mimics real sensor noise
- Works without Arduino
- Saves data to CSV

**Prompts:**
```
Stream duration in seconds (press Enter for continuous): [Enter 5 or press Enter]
Save data to CSV file? (y/n): y
```

---

## 🔍 Troubleshooting

### Arduino IDE Issues

#### Problem: "Serial port not found"
**Solution:**
1. Check USB cable is connected
2. Try **Tools** → **Port** → **Refresh/Rescan**
3. Restart Arduino IDE
4. Verify CH340 driver installed (see Arduino IDE Configuration)
5. Try different USB ports on Mac

#### Problem: "Compilation error"
**Solution:**
1. Ensure `eeg_read.ino` is in `arduino/` folder
2. Delete `.ino` file and re-open it
3. Check for typos in code
4. Restart Arduino IDE

#### Problem: "Upload failed"
**Solution:**
1. Correct serial port selected?
2. Arduino Uno board selected?
3. Try uploading again
4. Hold Arduino ground pin for 2 seconds, then upload

### Python Issues

#### Problem: "Serial connection timeout"
**Solution:**
1. Wrong USB port? Try another from `Tools` → `Port`
2. Arduino not programmed? Upload code first
3. Wrong baud rate? Set to 9600

#### Problem: "ImportError: No module named 'serial'"
**Solution:**
```bash
pip install pyserial
```

#### Problem: "Permission denied" on serial port
**Solution:**
```bash
sudo chmod 666 /dev/cu.usbserial-*
python3 python/eeg_serial_reader.py
```

### Hardware Issues

#### Problem: "No data readings"
**Solution:**
1. Check circuit connections (all 3 wires connected?)
2. AD8232 power light on?
3. Try moving sensor away from EMI sources (WiFi, phone)
4. Verify pin A0 is correctly connected

#### Problem: "Erratic readings"
**Solution:**
1. Add 0.1µF capacitor near sensor power
2. Move away from electrical interference
3. Use shielded USB cable
4. Check for loose connections

---

## 📊 Next Steps

Once everything works:

1. **Plot data in real-time** using matplotlib
2. **Process signals** with scipy.signal (filtering, FFT)
3. **Store data** in pandas DataFrames
4. **Train ML model** to detect patterns
5. **Build web dashboard** for visualization

---

## 📚 Useful Resources

- **Arduino Docs**: https://www.arduino.cc/en/Guide
- **PySerial Docs**: https://pyserial.readthedocs.io/
- **AD8232 Datasheet**: https://www.analog.com/en/products/ad8232.html
- **Python Basics**: https://docs.python.org/3/

---

## ✅ Checklist: Project Ready!

- [ ] Folder structure created
- [ ] Arduino IDE installed and configured
- [ ] Board: Arduino Uno selected
- [ ] COM port found and selected
- [ ] Arduino code uploaded successfully
- [ ] Serial Monitor shows data
- [ ] Python virtual environment created
- [ ] Dependencies installed (pyserial, numpy, etc.)
- [ ] Python reader script works
- [ ] Signal simulator tested
- [ ] Circuit connections verified
- [ ] Real-time data streaming working

---

**Congratulations!** Your NeuroSec AI project is ready. Start with the signal simulator, then move to real hardware when comfortable. 🚀
