# NeuroSec AI - Streamlit App - Quick Start Guide

## ⚡ 30-Second Setup

```bash
cd ~/NeuroSec_AI
source venv/bin/activate
streamlit run python/app.py
```

**That's it!** Browser opens automatically at `http://localhost:8501`

---

## 🎮 First Time Usage

### 1. **Test with Simulation (No Hardware)**

1. App loads → Sidebar automatically shows "Simulation" mode ✓
2. **Simulation Control** slider appears on sidebar
3. Move slider left-right to see graph update
4. Watch status change (Green/Orange/Red)
5. Select different modes: "Health Monitoring" vs "Authentication"

### 2. **Connect Arduino (Optional)**

1. Sidebar → **Data Source** → Select "Arduino"
2. Enter your port: `/dev/cu.usbserial-1410`
3. Click **"Connect to Arduino"**
4. If connected: 🟢 status shows, graph auto-updates
5. If failed: Falls back to Simulation automatically

---

## 📊 What You'll See

### Health Monitoring Mode
- Real-time graph of last 100 readings
- Threshold lines (green @ 400, red @ 700)
- Color-coded status box

### Authentication Mode
- Large access control display
- ✓ Access Granted (green)
- ✗ Access Denied (red)
- ◐ Verify Required (orange)

---

## 🎯 New Files Created

| File | Purpose |
|------|---------|
| `python/app.py` | Main Streamlit web application |
| `python/neurosec_reader.py` | Arduino & Simulation modules |
| `python/neurosec_processor.py` | Signal analysis & classification |
| `python/STREAMLIT_README.md` | Full documentation |

---

## 📚 Key Features

✓ **Real-time Visualization** - Live graphs with Plotly
✓ **Dual Modes** - Health Monitoring + Authentication  
✓ **Dual Sources** - Arduino + Simulation
✓ **Error Handling** - Graceful fallbacks
✓ **Statistics** - Live min/max/avg display
✓ **No Database** - Real-time only (simplicity)
✓ **Modular Code** - Easy to extend

---

## 🔧 Customization

### Change Stress Threshold

Edit `neurosec_processor.py`:
```python
STRESS_THRESHOLD = 700      # Change this value
```

### Change Graph History Size

Edit `app.py`:
```python
SignalProcessor(window_size=100)  # Change from 100 to something else
```

---

## 🆘 Quick Fixes

**"streamlit not found"**
```bash
source venv/bin/activate
pip install streamlit
```

**Arduino not connecting**
```bash
python3 python/find_arduino.py  # Find your port
# Update port in sidebar and try again
```

**Graph not updating**
- Click **Refresh** button
- Check browser console (F12)
- Restart app if needed

---

## 📖 Full Documentation

See `python/STREAMLIT_README.md` for:
- Complete feature guide
- Advanced customization
- Troubleshooting
- Data flow explanation
- Performance notes

---

## 🚀 Ready to Go!

```bash
streamlit run python/app.py
```

Enjoy! 🧠✨
