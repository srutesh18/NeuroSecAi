# NeuroSec AI - VS Code + Arduino Setup Complete

Your VS Code is now configured for Arduino development! ✓

## ✅ What I Already Set Up

- ✓ `.vscode/settings.json` - Arduino extension settings
- ✓ `.vscode/launch.json` - Debug configuration  
- ✓ `.vscode/tasks.json` - Build and upload tasks
- ✓ Python serial reader script
- ✓ Arduino code ready to upload

---

## 📋 What YOU Need to Do (3 Steps)

### **Step 1: Download Arduino IDE** (5 minutes)
1. Go to: https://www.arduino.cc/en/software
2. Download for macOS
3. Extract and move to Applications folder
4. Launch Arduino IDE once to initialize

### **Step 2: Install CH340 Driver** (Also needed for clones)
- Download: https://www.wch.cn/downloads/ch341ser_mac_zip.html
- Run installer and restart Mac

### **Step 3: Install Arduino Extension in VS Code** (2 minutes)
1. Open VS Code
2. Press `Cmd + Shift + X` (Extensions)
3. Search: `arduino`
4. Install **"Arduino"** by Microsoft
5. Wait for installation (~1 minute)

---

## 🎯 After Installation - Use These Commands

### In VS Code Terminal (`Ctrl + ~`):

**Verify Arduino code compiles:**
```bash
Cmd + Shift + B  (or Tasks → Arduino: Verify)
```

**Upload to Arduino:**
```bash
Run Tasks → Arduino: Upload
(Make sure Arduino is connected to USB first)
```

**Test Python Serial Reader:**
```bash
Run Tasks → Python: Run Serial Reader
```

**Test Signal Simulator (no hardware):**
```bash
Run Tasks → Python: Run Signal Simulator
```

---

## 🔧 Quick Setup Checklist

- [ ] Download Arduino IDE from arduino.cc/en/software
- [ ] Install CH340 driver (for USB)
- [ ] Connect Arduino to Mac via USB
- [ ] Install Arduino extension in VS Code (Marketplace)
- [ ] Restart VS Code
- [ ] Open [arduino/eeg_read.ino](../arduino/eeg_read.ino)
- [ ] Click "Upload" button or use Task
- [ ] Open [python/eeg_serial_reader.py](../python/eeg_serial_reader.py)
- [ ] Run Python reader script
- [ ] See live data! 🎉

---

## 📚 What Each Config File Does

### `.vscode/settings.json`
- Arduino extension preferences
- Default baud rate (9600)
- USB auto-detection enabled
- Python linting enabled

### `.vscode/tasks.json`
- **Arduino: Verify** - Compile code
- **Arduino: Upload** - Upload to board
- **Python: Run Serial Reader** - Read live data
- **Python: Run Signal Simulator** - Test without hardware

### `.vscode/launch.json`
- Debug configuration for Arduino code

---

## 🚀 Next Steps After Setup

1. **Test with Simulator First** (No hardware needed)
   ```bash
   Run Tasks → Python: Run Signal Simulator
   ```

2. **Connect Arduino Hardware**
   - AD8232 → Arduino Pin A0
   - GND → Arduino GND
   - 5V → Arduino 5V

3. **Upload Arduino Code**
   - Open [arduino/eeg_read.ino](../arduino/eeg_read.ino)
   - Run Tasks → Arduino: Upload

4. **Read Live Data**
   - Run Tasks → Python: Run Serial Reader
   - Watch data stream in real-time! 📊

---

## ⚠️ Important Notes

- **Port Name:** May vary. Check in Arduino IDE Tools → Port
- **Baud Rate:** Must be 9600 (both Arduino and Python)
- **USB Cable:** Use quality cable, not cheap ones
- **Driver:** If Arduino not recognized, restart Mac after CH340 driver install

---

## 🆘 Troubleshooting

**Arduino not found in VS Code:**
- Make sure Arduino IDE is installed first
- Restart VS Code
- Check Tools → Port in Arduino IDE window

**Upload fails:**
- Correct USB port selected?
- Arduino Uno board selected?
- Try again - sometimes first attempt fails

**Python can't connect to Arduino:**
- Arduino code uploaded successfully?
- Correct serial port entered?
- Wait 2 seconds after plugging in

---

**Questions?** Check `README.md` or `QUICK_REFERENCE.md` in the project folder.

**Ready to proceed!** Download Arduino IDE and come back when done. 🚀
