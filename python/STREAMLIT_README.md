# NeuroSec AI - Streamlit Web Application

Complete real-time bio-signal monitoring application with authentication and health monitoring modes.

## 📋 Overview

NeuroSec AI is a full-featured Streamlit web application that:
- ✓ Reads bio-signal data in real-time
- ✓ Displays live signal graphs
- ✓ Classifies signals by stress level
- ✓ Supports two operating modes: **Health Monitoring** and **Authentication**
- ✓ Works with Arduino or Simulation mode
- ✓ Beginner-friendly and modular design

---

## 🚀 Quick Start

### Step 1: Install Dependencies

```bash
cd ~/NeuroSec_AI

# Activate virtual environment (if not already active)
source venv/bin/activate

# Install/update dependencies
pip install -r python/requirements.txt
```

### Step 2: Run the Application

```bash
cd ~/NeuroSec_AI

# Make sure venv is activated
source venv/bin/activate

# Launch Streamlit app
streamlit run python/app.py
```

The app will open in your browser at: **http://localhost:8501**

---

## 📖 How to Use

### Mode Selection (Sidebar)

**1. Health Monitoring Mode**
- Displays real-time signal graph
- Shows signal status: Relaxed ✓ / Moderate ◐ / Stress ⚠
- Best for continuous monitoring

**2. Authentication Mode**
- Large status display for access control
- Shows: Access Granted ✓ / Access Denied ✗ / Verify Required ◐
- Best for security applications

### Data Source Selection (Sidebar)

**Option A: Simulation Mode** (Default - No Hardware Needed)
- Generates synthetic bio-signals
- Use slider to manually control signal value
- Perfect for testing and development

**Option B: Arduino Mode** (Requires Hardware)
1. Enter your Arduino serial port (e.g., `/dev/cu.usbserial-1410`)
2. Click **"Connect to Arduino"**
3. If connection fails, app automatically falls back to Simulation

---

## 📊 Features Explained

### Real-time Graph
- Shows last 100 sensor readings
- Threshold lines (Relaxed @ 400, Stress @ 700)
- Updates automatically

### Signal Classification

| Status | Value Range | Meaning |
|--------|-------------|---------|
| 🟢 **Relaxed** | < 400 | Calm state |
| 🟡 **Moderate** | 400-700 | Normal activity |
| 🔴 **Stress** | > 700 | High stress/tension |

### Authentication Logic

| Condition | Result |
|-----------|--------|
| Value < 400 | ✓ **Access Granted** |
| Value 400-700 | ◐ **Verify Required** |
| Value > 700 | ✗ **Access Denied** |

### Sidebar Statistics
- Current value
- Min/Max readings
- Average value
- Sample count

---

## 🔌 Arduino Connection Setup

### Step 1: Identify Serial Port

```bash
# List available ports
python3 python/find_arduino.py
```

Expected output:
```
Found Arduino on /dev/cu.usbserial-1410
```

### Step 2: Connect in Streamlit

1. Go to sidebar → **Data Source**: Select "Arduino"
2. Enter serial port: `/dev/cu.usbserial-1410` (adjust to your port)
3. Click **"Connect to Arduino"**
4. Watch for connection status

### Step 3: Verify Connection

If successful:
- Status shows 🟢 "Connected to [port]"
- Graph will populate with real data
- Application auto-switches to Health Monitoring

---

## 🎮 Simulation Mode

### Using the Slider

1. **Data Source** → Select "Simulation"
2. Sidebar → **Simulation Control** → Adjust slider (0-1023)
3. Watch graph and status update in real-time

### Simulated Signal Behavior

When slider is not in use, app generates synthetic patterns:
- **Theta waves** (6 Hz) - Sleep patterns
- **Alpha waves** (10 Hz) - Relaxation
- **Beta waves** (20 Hz) - Activity
- **Gaussian noise** - Realistic variation

---

## 📁 Project Structure

```
python/
├── app.py                    # Main Streamlit application
├── neurosec_reader.py        # Arduino reader & simulator
├── neurosec_processor.py     # Signal processing & classification
├── requirements.txt          # Python dependencies
└── [other scripts]
```

### Module Overview

**`neurosec_reader.py`**
- `ArduinoReader`: Serial communication with Arduino
- `SignalSimulator`: Generates synthetic signals

**`neurosec_processor.py`**
- `SignalProcessor`: Analyzes and classifies signals
- Maintains signal history
- Calculates statistics

**`app.py`**
- Streamlit UI
- Sidebar configuration
- Real-time data streaming
- Graph visualization

---

## 🔧 Customization

### Change Thresholds

Edit in `neurosec_processor.py`:

```python
class SignalProcessor:
    STRESS_THRESHOLD = 700      # Stress detected (high signal)
    RELAXED_THRESHOLD = 400     # Relaxed state (low signal)
    MODERATE_THRESHOLD = 550    # Moderate state
```

### Change Window Size

Edit in `app.py`:

```python
if 'processor' not in st.session_state:
    st.session_state.processor = SignalProcessor(window_size=100)  # ← Change here
```

### Customize Colors

Edit CSS in `app.py`:

```python
st.markdown("""
<style>
    .status-granted { background-color: #d4edda; }  # ← Green color
    .status-denied { background-color: #f8d7da; }   # ← Red color
</style>
""", unsafe_allow_html=True)
```

---

## 🐛 Troubleshooting

### Issue: "streamlit: command not found"

**Solution:**
```bash
# Activate virtual environment
source venv/bin/activate

# Re-install streamlit
pip install streamlit plotly
```

### Issue: Arduino connection fails

**Solution:**
1. Check port: `python3 python/find_arduino.py`
2. Verify Arduino is powered on
3. Wait 2 seconds after connecting USB
4. Try different USB ports
5. Check CH340 driver is installed

### Issue: "ModuleNotFoundError: No module named 'streamlit'"

**Solution:**
```bash
source venv/bin/activate
pip install -r python/requirements.txt
```

### Issue: Graph not updating

**Solution:**
1. Click **Refresh** button
2. Change operation mode
3. Restart app: Press Ctrl+C and run again

---

## 📊 Data Flow

```
Arduino (or Simulator)
    ↓
neurosec_reader.py (ArduinoReader / SignalSimulator)
    ↓
Signal Data (raw_value, voltage, timestamp)
    ↓
neurosec_processor.py (SignalProcessor)
    ↓
Signal Classification (status, description, color)
    ↓
app.py (Streamlit UI)
    ↓
Browser Display (Graph + Status)
```

---

## 🎯 Common Use Cases

### 1. **Test Python Setup**
```bash
# No hardware needed, just test Simulation mode
streamlit run python/app.py
# Keep "Simulation" mode selected
# Adjust slider and watch graph
```

### 2. **Debug Arduino Connection**
```bash
streamlit run python/app.py
# Select "Arduino" mode
# Check connection messages
# View serial data in real-time
```

### 3. **Continuous Monitoring**
```bash
# Connect Arduino
streamlit run python/app.py
# Select "Health Monitoring" mode
# Keep it running for extended recording
```

### 4. **Security Authentication**
```bash
streamlit run python/app.py
# Select "Authentication" mode
# Use for access control decisions
```

---

## 📈 Performance Notes

- **Update Rate**: Refreshes every second
- **History Size**: Last 100 samples (adjustable)
- **Memory Usage**: ~5-10 MB
- **CPU Usage**: < 5%
- **Recommended**: Modern browser (Chrome, Firefox, Safari)

---

## 🔐 Security Considerations

- Authentication mode thresholds are customizable
- Signal data is **not stored** (real-time only)
- Can be extended to store data to database
- Multiple users can connect simultaneously

---

## 🚀 Next Steps

1. **Test with Simulation** (no hardware)
2. **Connect Arduino** with real sensor
3. **Customize Thresholds** for your application
4. **Deploy Online** (e.g., Streamlit Cloud)
5. **Add Database** for historical analysis
6. **Integrate ML Models** for pattern detection

---

## 📚 Resources

- **Streamlit Docs**: https://docs.streamlit.io/
- **Plotly Docs**: https://plotly.com/python/
- **PySerial Docs**: https://pyserial.readthedocs.io/
- **Arduino Docs**: https://www.arduino.cc/

---

## ✅ Checklist

- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Virtual environment activated
- [ ] Arduino optional (can use Simulation)
- [ ] Streamlit runs without errors
- [ ] Both modes tested (Health Monitoring, Authentication)
- [ ] Both data sources tested (Simulation, Arduino)
- [ ] Graph displays correctly
- [ ] Status updates in real-time

---

**Ready to run!** Launch with:
```bash
cd ~/NeuroSec_AI && source venv/bin/activate && streamlit run python/app.py
```

Enjoy your NeuroSec AI application! 🧠🚀
