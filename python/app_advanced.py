"""
NeuroSec AI - Advanced Brainwave Authentication & Health Monitoring Platform
Modern, futuristic Streamlit web application with dark theme and neon UI
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import time
import numpy as np
from datetime import datetime
from collections import deque


# ═══════════════════════════════════════════════════════════════════════════
# PAGE CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════

st.set_page_config(
    page_title="NeuroSec AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enable smooth scrolling behavior
st.markdown("""
<style>
    html, body {
        scroll-behavior: smooth !important;
    }
    .main {
        overflow-y: auto !important;
    }
</style>
""", unsafe_allow_html=True)

# Show demo mode indicator at the very top
if True:
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        st.markdown(
            "<div style='text-align: center; color: #ffc800; font-weight: 700; padding: 0.5rem; "
            "border: 2px solid #ffc800; border-radius: 8px; background: rgba(255, 200, 0, 0.05);'>"
            "🧪 Demo Mode: Simulated EEG Input</div>",
            unsafe_allow_html=True
        )
    st.markdown("")


# ═══════════════════════════════════════════════════════════════════════════
# CUSTOM DARK THEME WITH NEON COLORS
# ═══════════════════════════════════════════════════════════════════════════

st.markdown("""
<style>
    /* Dark background */
    .stApp {
        background: linear-gradient(135deg, #0a0e27 0%, #1a1a3e 100%) !important;
        color: #e0e0e0 !important;
    }
    
    /* Section container */
    .main > div:first-child {
        background: transparent !important;
    }
    
    /* Main container */
    .main {
        background: transparent !important;
        padding: 2rem !important;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f0f2e 0%, #1a1a3e 100%) !important;
        border-right: 2px solid #00ff88 !important;
    }
    
    /* Header styling */
    h1, h2, h3 {
        color: #00ff88 !important;
        text-shadow: 0 0 10px #00ff88 !important;
        font-weight: 700 !important;
    }
    
    /* Subtitle */
    .subtitle {
        color: #00ccff !important;
        font-size: 1.3rem !important;
        text-align: center !important;
        margin: 1rem 0 !important;
        text-shadow: 0 0 8px #00ccff !important;
    }
    
    /* Neon boxes */
    .neon-box-success {
        background: rgba(0, 255, 136, 0.1) !important;
        border: 2px solid #00ff88 !important;
        border-radius: 15px !important;
        padding: 2rem !important;
        text-align: center !important;
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.5), inset 0 0 20px rgba(0, 255, 136, 0.1) !important;
        margin: 1rem 0 !important;
    }
    
    .neon-box-danger {
        background: rgba(255, 0, 68, 0.1) !important;
        border: 2px solid #ff0044 !important;
        border-radius: 15px !important;
        padding: 2rem !important;
        text-align: center !important;
        box-shadow: 0 0 20px rgba(255, 0, 68, 0.5), inset 0 0 20px rgba(255, 0, 68, 0.1) !important;
        margin: 1rem 0 !important;
    }
    
    .neon-box-warning {
        background: rgba(255, 200, 0, 0.1) !important;
        border: 2px solid #ffc800 !important;
        border-radius: 15px !important;
        padding: 2rem !important;
        text-align: center !important;
        box-shadow: 0 0 20px rgba(255, 200, 0, 0.5), inset 0 0 20px rgba(255, 200, 0, 0.1) !important;
        margin: 1rem 0 !important;
    }
    
    .neon-box-info {
        background: rgba(0, 204, 255, 0.1) !important;
        border: 2px solid #00ccff !important;
        border-radius: 15px !important;
        padding: 1.5rem !important;
        box-shadow: 0 0 15px rgba(0, 204, 255, 0.3) !important;
        margin: 0.5rem 0 !important;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #00ff88 0%, #00ccff 100%) !important;
        color: #000 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.8rem 2rem !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        cursor: pointer !important;
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.4) !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.8) !important;
        transform: scale(1.05) !important;
    }
    
    /* Large action button */
    .big-button {
        background: linear-gradient(135deg, #00ff88 0%, #00ccff 100%) !important;
        color: #000 !important;
        font-size: 1.5rem !important;
        font-weight: 700 !important;
        padding: 1.5rem 3rem !important;
        border-radius: 15px !important;
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.6) !important;
        width: 100%;
        text-align: center;
        border: none !important;
    }
    
    /* Text styling */
    .success-text {
        color: #00ff88 !important;
        font-weight: 700 !important;
        font-size: 1.5rem !important;
        text-shadow: 0 0 10px #00ff88 !important;
    }
    
    .danger-text {
        color: #ff0044 !important;
        font-weight: 700 !important;
        font-size: 1.5rem !important;
        text-shadow: 0 0 10px #ff0044 !important;
    }
    
    .warning-text {
        color: #ffc800 !important;
        font-weight: 700 !important;
        font-size: 1.5rem !important;
        text-shadow: 0 0 10px #ffc800 !important;
    }
    
    .info-text {
        color: #00ccff !important;
        font-weight: 600 !important;
    }
    
    /* Metrics */
    .metric-label {
        color: #00ccff !important;
    }
    
    .metric-value {
        color: #00ff88 !important;
        font-size: 2rem !important;
    }
    
    /* Loading animation text */
    .loading-text {
        color: #00ccff !important;
        font-size: 1.2rem !important;
        animation: pulse 1.5s infinite !important;
        text-align: center !important;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    /* Graph styling */
    .plotly {
        background: transparent !important;
    }
    
    /* Center content */
    .center-text {
        text-align: center !important;
    }
    
    /* Landing page title */
    .landing-title {
        font-size: 4rem !important;
        color: #00ff88 !important;
        text-shadow: 0 0 30px #00ff88, 0 0 60px #00ff88 !important;
        text-align: center !important;
        font-weight: 900 !important;
        margin: 2rem 0 !important;
    }
    
    .landing-subtitle {
        font-size: 1.5rem !important;
        color: #00ccff !important;
        text-shadow: 0 0 15px #00ccff !important;
        text-align: center !important;
        margin: 1rem 0 3rem 0 !important;
    }
    
    /* Mode button styling */
    .mode-button {
        background: linear-gradient(135deg, #1a1a3e 0%, #2a2a5e 100%) !important;
        border: 2px solid #00ff88 !important;
        border-radius: 15px !important;
        padding: 2rem !important;
        text-align: center !important;
        cursor: pointer !important;
        box-shadow: 0 0 15px rgba(0, 255, 136, 0.3) !important;
        transition: all 0.3s ease !important;
        color: #e0e0e0 !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
    }
    
    .mode-button:hover {
        border-color: #00ccff !important;
        box-shadow: 0 0 25px rgba(0, 204, 255, 0.6) !important;
        transform: translateY(-5px) !important;
    }
    
    /* Confidence display */
    .confidence-display {
        color: #00ff88 !important;
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        text-shadow: 0 0 20px #00ff88 !important;
    }
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════
# SESSION STATE INITIALIZATION
# ═══════════════════════════════════════════════════════════════════════════

if 'app_mode' not in st.session_state:
    st.session_state.app_mode = None  # None = Landing page

if 'data_source' not in st.session_state:
    st.session_state.data_source = "Simulation"

if 'scan_complete' not in st.session_state:
    st.session_state.scan_complete = False

if 'last_value' not in st.session_state:
    st.session_state.last_value = 512

if 'signal_history' not in st.session_state:
    st.session_state.signal_history = deque(maxlen=150)

if 'scan_confidence' not in st.session_state:
    st.session_state.scan_confidence = 0

if 'signal_quality' not in st.session_state:
    st.session_state.signal_quality = 1

if 'lead_off' not in st.session_state:
    st.session_state.lead_off = 0

if 'bpm' not in st.session_state:
    st.session_state.bpm = 0

if 'min_value' not in st.session_state:
    st.session_state.min_value = 0

if 'avg_value' not in st.session_state:
    st.session_state.avg_value = 512

if 'max_value' not in st.session_state:
    st.session_state.max_value = 1023


# ═══════════════════════════════════════════════════════════════════════════
# UTILITY FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════

def classify_signal(value):
    """Classify signal as relaxed, moderate, or stress"""
    if value < 400:
        return "relaxed", "Normal", "✅"
    elif value > 700:
        return "stress", "Stress Detected", "❌"
    else:
        return "moderate", "Moderate State", "⚠️"

def get_authentication_status(value):
    """Get authentication result"""
    if value < 400:
        return "granted", "Access Granted ✅", "#00ff88"
    elif value > 700:
        return "denied", "Access Denied ❌\n(Stress Detected)", "#ff0044"
    else:
        return "moderate", "Verify Required ⚠️", "#ffc800"

def classify_disease(value):
    """Classify neural condition based on signal value"""
    if value < 300:
        return {
            "condition": "Cognitive Decline Pattern (Alzheimer's-like)",
            "icon": "🧠",
            "emoji_icon": "⚠️",
            "color": "warning",
            "hex_color": "#ffc800",
            "insight": "📋 Insight: Patterns suggest reduced neural activity. Recommend cognitive assessment and medical consultation."
        }
    elif value < 500:
        return {
            "condition": "Normal Brain Activity",
            "icon": "✅",
            "emoji_icon": "🟢",
            "color": "success",
            "hex_color": "#00ff88",
            "insight": "📋 Insight: Optimal neural patterns. Brain activity is within healthy range."
        }
    elif value < 700:
        return {
            "condition": "Insomnia / Irregular Sleep Pattern",
            "icon": "🌙",
            "emoji_icon": "🔵",
            "color": "info",
            "hex_color": "#00ccff",
            "insight": "📋 Insight: Irregular neural activity may indicate sleep disturbance. Recommend rest and sleep hygiene review."
        }
    elif value < 850:
        return {
            "condition": "Stress / Anxiety Detected",
            "icon": "😰",
            "emoji_icon": "🟠",
            "color": "warning",
            "hex_color": "#ff9800",
            "insight": "📋 Insight: Elevated neural stress markers detected. Recommend relaxation techniques and stress management."
        }
    else:
        return {
            "condition": "Critical Neural Anomaly",
            "icon": "🚨",
            "emoji_icon": "🔴",
            "color": "error",
            "hex_color": "#ff0044",
            "insight": "📋 Insight: Critical neural activity pattern detected. Immediate medical evaluation recommended."
        }

def generate_signal(manual_value=None):
    """Generate signal data with continuous variation and metrics"""
    if manual_value is not None:
        # Add small random variation to manual value (±5%) for realism
        variation = np.random.randint(-50, 51)
        raw_value = int(np.clip(manual_value + variation, 0, 1023))
    else:
        # Synthetic signal with high variability
        t = len(st.session_state.signal_history) / 50.0  # Faster oscillation
        theta = 120 * np.sin(2 * np.pi * 4 * t)  # Increased amplitude
        alpha = 180 * np.sin(2 * np.pi * 8 * t + np.random.uniform(0, 2*np.pi))  # Random phase
        beta = 80 * np.sin(2 * np.pi * 15 * t)  # Increased amplitude
        noise = np.random.normal(0, 50)  # Increased noise for variation
        random_spike = np.random.randint(-30, 31)  # Random spikes
        
        raw_value = int(np.clip(theta + alpha + beta + noise + random_spike + 512, 0, 1023))
    
    # Calculate signal quality (good if value in healthy range 300-900)
    signal_quality = 1 if 300 <= raw_value <= 900 else 0
    
    # Simulate lead-off detection (rarely disconnected, 5% chance)
    lead_off = 1 if np.random.random() < 0.05 else 0
    
    # Estimate BPM based on signal (realistic range 60-100 when signal > 600)
    if raw_value > 600 and not lead_off:
        bpm = max(60, min(100, 60 + (raw_value - 600) / 10.0 + np.random.randint(-5, 5)))
    else:
        bpm = 0
    
    # Calculate min/max/avg from history (simplified)
    if st.session_state.signal_history:
        values = list(st.session_state.signal_history)
        min_value = min(values)
        max_value = max(values)
        avg_value = int(np.mean(values))
    else:
        min_value = raw_value
        max_value = raw_value
        avg_value = raw_value
    
    return {
        'timestamp_ms': int(datetime.now().timestamp() * 1000),
        'raw_value': raw_value,
        'voltage': raw_value * 0.1,  # Convert to voltage
        'signal_quality': signal_quality,
        'lead_off': lead_off,
        'bpm': bpm,
        'min_value': min_value,
        'avg_value': avg_value,
        'max_value': max_value
    }

def create_signal_chart(history):
    """Create interactive signal graph"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        y=list(history),
        mode='lines',
        name='Brain Signal',
        line=dict(
            color='#00ff88',
            width=3,
        ),
        fill='tozeroy',
        fillcolor='rgba(0, 255, 136, 0.2)',
    ))
    
    # Add threshold lines
    fig.add_hline(y=400, line_dash="dash", line_color="#00ff88", 
                 annotation_text="Relaxed (400)", annotation_position="right")
    fig.add_hline(y=700, line_dash="dash", line_color="#ff0044",
                 annotation_text="Stress (700)", annotation_position="right")
    
    fig.update_layout(
        title="Live Brainwave Activity",
        xaxis_title="Sample #",
        yaxis_title="Signal Amplitude (0-1023)",
        hovermode='x unified',
        height=400,
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(10, 14, 39, 0.5)',
        font=dict(color='#e0e0e0'),
        xaxis=dict(gridcolor='rgba(0, 255, 136, 0.1)'),
        yaxis=dict(gridcolor='rgba(0, 255, 136, 0.1)'),
    )
    
    return fig


# ═══════════════════════════════════════════════════════════════════════════
# SIDEBAR CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════

with st.sidebar:
    st.markdown("# ⚙️ SYSTEM CONTROL")
    st.markdown("---")
    
    # Status indicator
    st.markdown("### 📡 System Status")
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(f"<div style='font-size: 2rem; color: #00ff88;'>●</div>", unsafe_allow_html=True)
    with col2:
        st.markdown("<span style='color: #00ff88; font-weight: 700;'>ONLINE</span>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Mode selection
    if st.session_state.app_mode is not None:
        st.markdown("### 🎯 Operating Mode")
        mode_options = {
            "🔐 Authentication": "authentication",
            "🏥 Health Monitoring": "monitoring"
        }
        
        # Get current selection label
        current_label = "🔐 Authentication" if st.session_state.app_mode == "authentication" else "🏥 Health Monitoring"
        
        mode_choice = st.radio(
            "Select mode:",
            list(mode_options.keys()),
            index=list(mode_options.keys()).index(current_label),
            label_visibility="collapsed",
            key="mode_selection"
        )
        
        st.session_state.app_mode = mode_options[mode_choice]
    
    st.markdown("---")
    
    # Data source
    st.markdown("### 📊 Data Source")
    data_choice = st.radio(
        "Select source:",
        ["🎮 Simulation Mode", "🔌 Arduino Mode"],
        label_visibility="collapsed"
    )
    
    if "Simulation" in data_choice:
        st.session_state.data_source = "Simulation"
    else:
        st.session_state.data_source = "Arduino"
    
    # Simulation controls
    if st.session_state.data_source == "Simulation":
        st.markdown("### 🎚️ Signal Control")
        signal_value = st.slider(
            "Brain Signal",
            0, 1023, 512,
            key="signal_slider",
            label_visibility="collapsed"
        )
    else:
        signal_value = None
    
    st.markdown("---")
    
    # Statistics
    if len(st.session_state.signal_history) > 0:
        st.markdown("### 📈 Statistics")
        history_array = np.array(list(st.session_state.signal_history))
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Current", f"{history_array[-1]}")
            st.metric("Min", f"{history_array.min()}")
        with col2:
            st.metric("Max", f"{history_array.max()}")
            st.metric("Avg", f"{history_array.mean():.0f}")
    
    st.markdown("---")
    
    # Info
    st.markdown("### ℹ️ About")
    st.info(
        "**NeuroSec AI** uses advanced brainwave analysis for authentication and health monitoring. "
        "Demo mode uses simulated signals."
    )
    
    if st.button("🔙 Back to Home"):
        st.session_state.app_mode = None
        st.session_state.scan_complete = False
        st.rerun()


# ═══════════════════════════════════════════════════════════════════════════
# LANDING PAGE
# ═══════════════════════════════════════════════════════════════════════════

if st.session_state.app_mode is None:
    
    # Header
    st.markdown("""
    <div style="text-align: center; padding: 3rem 0;">
        <div style="font-size: 5rem; margin-bottom: 1rem;">🧠</div>
        <div class="landing-title">NeuroSec AI</div>
        <div class="landing-subtitle">
            Brainwave-Based Authentication & Mental Intelligence
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Description
    st.markdown("""
    <div style="text-align: center; color: #e0e0e0; font-size: 1.1rem; margin: 2rem 0;">
    Advanced biometric authentication using real-time brainwave analysis. 
    Secure your digital life with the future of authentication.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("")
    st.markdown("")
    
    # Mode selection buttons
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="text-align: center;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">🔐</div>
            <h3 style="color: #00ccff;">Authentication Mode</h3>
            <p style="color: #e0e0e0;">Secure access control using brainwave patterns</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔓 Enter Authentication Mode", use_container_width=True, key="auth_mode_btn"):
            st.session_state.app_mode = "authentication"
            st.rerun()
    
    with col2:
        st.markdown("""
        <div style="text-align: center;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">🏥</div>
            <h3 style="color: #00ccff;">Health Monitoring</h3>
            <p style="color: #e0e0e0;">Real-time brainwave and stress analysis</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("📊 Enter Health Monitoring", use_container_width=True, key="health_mode_btn"):
            st.session_state.app_mode = "monitoring"
            st.rerun()
    
    st.markdown("")
    st.markdown("---")
    
    # Features
    st.markdown("<h3 style='text-align: center; color: #00ff88;'>✨ Features</h3>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="neon-box-info">
            <div style="font-size: 2rem;">⚡</div>
            <b>Real-Time</b><br>
            Instant biometric analysis
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="neon-box-info">
            <div style="font-size: 2rem;">🔒</div>
            <b>Secure</b><br>
            Advanced signal processing
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="neon-box-info">
            <div style="font-size: 2rem;">🎯</div>
            <b>Accurate</b><br>
            AI-powered classification
        </div>
        """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════
# AUTHENTICATION MODE
# ═══════════════════════════════════════════════════════════════════════════

elif st.session_state.app_mode == "authentication":
    
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <div style="font-size: 3rem;">🔐</div>
        <h1 style="color: #00ff88;">AUTHENTICATION MODE</h1>
        <p style="color: #00ccff; font-size: 1.1rem;">Brainwave Pattern Recognition</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Scan button - larger and more prominent
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🧠 Start Brain Scan", use_container_width=True, key="scan_btn"):
            st.session_state.scan_complete = False
            
            # Enhanced scanning animation with progress
            with st.container():
                placeholder_status = st.empty()
                placeholder_progress = st.empty()
                
                # Stage 1: Initialize scan
                placeholder_status.info("🔍 Initializing neural sensor array...")
                time.sleep(0.8)
                
                # Stage 2: Acquiring signal
                placeholder_progress.warning("📊 Acquiring brainwave signals...")
                time.sleep(1.0)
                
                # Stage 3: Analyzing
                placeholder_status.info("🤖 AI analysis in progress...")
                time.sleep(0.5)
                
                # Stage 4: Neural pattern analysis
                placeholder_progress.info("🧠 Analyzing neural patterns...")
                time.sleep(2.0)
                
                # Generate signal value - use slider value for authentication scan
                slider_val = None
                try:
                    slider_val = st.session_state.get('signal_slider', None)
                except:
                    slider_val = 512
                
                # Use slider value if available, otherwise generate new signal
                if slider_val is not None and slider_val != 512:
                    signal_data = generate_signal(manual_value=slider_val)
                else:
                    signal_data = generate_signal()
                
                # Extract raw value and metrics
                signal_value = signal_data['raw_value']
                st.session_state.signal_quality = signal_data.get('signal_quality', 1)
                st.session_state.lead_off = signal_data.get('lead_off', 0)
                st.session_state.bpm = signal_data.get('bpm', 0)
                st.session_state.min_value = signal_data.get('min_value', 0)
                st.session_state.avg_value = signal_data.get('avg_value', signal_value)
                st.session_state.max_value = signal_data.get('max_value', 1023)
                
                st.session_state.last_value = int(signal_value)
                st.session_state.signal_history.append(st.session_state.last_value)
                
                # Generate confidence (more realistic: 88-97%)
                st.session_state.scan_confidence = np.random.randint(88, 97)
                
                st.session_state.scan_complete = True
                placeholder_status.empty()
                placeholder_progress.empty()
    
    with col2:
        # Info panel
        st.markdown("""
        <div class="neon-box-info">
            <b>🚀 AI Engine</b><br>
            Status: <span style="color: #00ff88;">ACTIVE</span><br>
            Model: v3.1 Neural<br>
            <span style="font-size: 0.85rem; color: #00ccff;">Real-time Processing</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("")
    
    # Results display
    if st.session_state.scan_complete:
        st.markdown("<br>", unsafe_allow_html=True)
        
        auth_status, message, color = get_authentication_status(st.session_state.last_value)
        
        # Live signal display - prominent
        st.markdown(f"""
        <div style="text-align: center; background: rgba(0, 255, 136, 0.05); 
                    border: 2px solid #00ccff; border-radius: 10px; padding: 1rem; margin: 1rem 0;">
            <span style="color: #00ccff; font-size: 0.9rem; font-weight: 600;">📡 SIGNAL VALUE</span><br>
            <span style="font-size: 2.5rem; color: #00ff88; font-weight: 700;">{st.session_state.last_value}</span>
            <span style="color: #e0e0e0; font-size: 1rem;">/1023</span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Determine box type and show result
        if auth_status == "granted":
            st.success("✅ **Access Granted!** Your brainwave pattern matches the authorized profile.", icon="✅")
            st.markdown(f"""
            <div class="neon-box-success">
                <div style="font-size: 2.5rem; margin-bottom: 1rem;">🟢</div>
                <h2 style="color: #00ff88;">AUTHENTICATION SUCCESSFUL</h2>
                <p style="color: #e0e0e0; font-size: 1rem; margin: 1rem 0;">Optimal neural state detected</p>
            </div>
            """, unsafe_allow_html=True)
        
        elif auth_status == "denied":
            st.error("❌ **Access Denied!** ⚠️ Abnormal neural pattern detected. Access temporarily restricted.", icon="🚫")
            st.markdown(f"""
            <div class="neon-box-danger">
                <div style="font-size: 2.5rem; margin-bottom: 1rem;">🔴</div>
                <h2 style="color: #ff0044;">AUTHENTICATION FAILED</h2>
                <p style="color: #e0e0e0; font-size: 1rem; margin: 1rem 0;">High stress or anomalous neural activity detected</p>
                <p style="color: #ffc800; font-size: 0.95rem;">💡 Recommendation: Take a 5-minute break and try again</p>
            </div>
            """, unsafe_allow_html=True)
        
        else:
            st.warning("⚠️ **Verification Required!** ⚠️ Moderate activity detected. Additional verification required.", icon="⚠")
            st.markdown(f"""
            <div class="neon-box-warning">
                <div style="font-size: 2.5rem; margin-bottom: 1rem;">🟡</div>
                <h2 style="color: #ffc800;">VERIFICATION NEEDED</h2>
                <p style="color: #e0e0e0; font-size: 1rem; margin: 1rem 0;">Moderate neural activity - additional checks required</p>
                <p style="color: #00ccff; font-size: 0.95rem;">💡 Try again or contact administrator</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Details in columns
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class="neon-box-info" style="text-align: center;">
                <b>Signal Value</b><br>
                <span style="font-size: 1.8rem; color: #00ff88;">{st.session_state.last_value}</span>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="neon-box-info" style="text-align: center;">
                <b>AI Confidence</b><br>
                <span style="font-size: 1.8rem; color: #00ccff;">{st.session_state.scan_confidence}%</span>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            status_display = "✅ GRANTED" if auth_status == "granted" else "❌ DENIED" if auth_status == "denied" else "⚠️ PENDING"
            status_color = "#00ff88" if auth_status == "granted" else "#ff0044" if auth_status == "denied" else "#ffc800"
            st.markdown(f"""
            <div class="neon-box-info" style="text-align: center;">
                <b>Result</b><br>
                <span style="font-size: 1.8rem; color: {status_color};">{status_display}</span>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("")



# ═══════════════════════════════════════════════════════════════════════════
# HEALTH MONITORING MODE
# ═══════════════════════════════════════════════════════════════════════════

elif st.session_state.app_mode == "monitoring":
    
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <div style="font-size: 3rem;">🏥</div>
        <h1 style="color: #00ff88;">HEALTH MONITORING</h1>
        <p style="color: #00ccff; font-size: 1.1rem;">Real-Time Brainwave Analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Get current slider value or use default
    slider_val = None
    if st.session_state.data_source == "Simulation":
        # Try to get slider value from session state, default to 512
        try:
            slider_val = st.session_state.get('signal_slider', None)
            if slider_val is None:
                slider_val = 512
        except:
            slider_val = 512
    
    # Generate new signal - always updates with variation
    signal_data = generate_signal(manual_value=slider_val)
    
    # Extract raw value and metrics from signal data
    new_signal = signal_data['raw_value']
    st.session_state.signal_quality = signal_data.get('signal_quality', 1)
    st.session_state.lead_off = signal_data.get('lead_off', 0)
    st.session_state.bpm = signal_data.get('bpm', 0)
    st.session_state.min_value = signal_data.get('min_value', 0)
    st.session_state.avg_value = signal_data.get('avg_value', new_signal)
    st.session_state.max_value = signal_data.get('max_value', 1023)
    
    st.session_state.signal_history.append(new_signal)
    st.session_state.last_value = new_signal
    
    # Create graph
    status, status_name, emoji = classify_signal(new_signal)
    
    # Display graph with better spacing
    st.markdown("")
    st.markdown("<h3 style='text-align: center; color: #00ff88;'>📈 Live Neural Signal Analysis</h3>",unsafe_allow_html=True)
    fig = create_signal_chart(st.session_state.signal_history)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    
    # Get disease classification
    disease_info = classify_disease(new_signal)
    
    st.markdown("")
    
    # Live signal display - prominent
    st.markdown(f"""
    <div style="text-align: center; background: rgba(0, 255, 136, 0.05); 
                border: 2px solid #00ccff; border-radius: 10px; padding: 1.2rem; margin: 1.5rem 0;">
        <span style="color: #00ccff; font-size: 0.85rem; font-weight: 600;">📡 SIGNAL VALUE</span><br>
        <span style="font-size: 2.8rem; color: #00ff88; font-weight: 700;">{new_signal}</span>
        <span style="color: #e0e0e0; font-size: 1.1rem;">/1023</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("")
    
    # Disease/Condition Classification Section
    st.markdown("---")
    st.markdown("<h3 style='text-align: center; color: #00ccff;'>🧠 Detected Medical Condition</h3>", unsafe_allow_html=True)
    st.markdown("")
    
    # Create condition display with appropriate styling
    if disease_info["color"] == "success":
        st.success(f"{disease_info['icon']} **{disease_info['condition']}**", icon="✅")
    elif disease_info["color"] == "warning":
        st.warning(f"{disease_info['icon']} **{disease_info['condition']}**", icon="⚠️")
    elif disease_info["color"] == "error":
        st.error(f"{disease_info['icon']} **{disease_info['condition']}**", icon="🚫")
    else:  # info
        st.info(f"{disease_info['icon']} **{disease_info['condition']}**", icon="ℹ️")
    
    st.markdown(f"""
    <div style="background: rgba({int(disease_info['hex_color'][1:3], 16)}, {int(disease_info['hex_color'][3:5], 16)}, {int(disease_info['hex_color'][5:7], 16)}, 0.1); 
                border-left: 4px solid {disease_info['hex_color']}; 
                padding: 1rem; border-radius: 8px; margin: 1rem 0;">
        <p style="color: #e0e0e0; font-size: 0.95rem; margin: 0;">{disease_info['insight']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("")
    
    # Signal Quality & Advanced Metrics Section
    st.markdown("---")
    st.markdown("<h3 style='text-align: center; color: #00ccff;'>📊 Signal Quality & Analytics</h3>", unsafe_allow_html=True)
    st.markdown("")
    
    # Quality metrics in columns
    q1, q2, q3, q4 = st.columns(4)
    
    with q1:
        quality_status = "✅ Good" if st.session_state.get('signal_quality', 1) else "❌ Poor"
        quality_color = "#00ff88" if st.session_state.get('signal_quality', 1) else "#ff0044"
        st.markdown(f"""
        <div class="neon-box-info" style="text-align: center;">
            <b>Signal Quality</b><br>
            <span style="font-size: 1.4rem; color: {quality_color};">{quality_status}</span>
        </div>
        """, unsafe_allow_html=True)
    
    with q2:
        lead_off_status = "🟢 Connected" if not st.session_state.get('lead_off', 0) else "🔴 Disconnected"
        lead_off_color = "#00ff88" if not st.session_state.get('lead_off', 0) else "#ff0044"
        st.markdown(f"""
        <div class="neon-box-info" style="text-align: center;">
            <b>Electrode Status</b><br>
            <span style="font-size: 1.2rem; color: {lead_off_color};">{lead_off_status}</span>
        </div>
        """, unsafe_allow_html=True)
    
    with q3:
        current_bpm = st.session_state.get('bpm', 0)
        bpm_color = "#00ff88" if 60 <= current_bpm <= 100 else "#ffc800" if current_bpm > 100 else "#e0e0e0"
        st.markdown(f"""
        <div class="neon-box-info" style="text-align: center;">
            <b>Heart Rate</b><br>
            <span style="font-size: 1.6rem; color: {bpm_color};">{"💗" if current_bpm > 0 else "—"}</span><br>
            <span style="font-size: 1rem; color: #00ccff;">{int(current_bpm)} BPM</span>
        </div>
        """, unsafe_allow_html=True)
    
    with q4:
        st.markdown(f"""
        <div class="neon-box-info" style="text-align: center;">
            <b>Sampling Info</b><br>
            <span style="font-size: 1.2rem; color: #00ccff;">~100 Hz</span><br>
            <span style="font-size: 0.85rem; color: #e0e0e0;">Filtered</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("")
    
    # Statistics display
    st.markdown("<h4 style='color: #00ccff;'>📈 Real-time Statistics</h4>", unsafe_allow_html=True)
    
    stat_col1, stat_col2, stat_col3 = st.columns(3)
    
    with stat_col1:
        min_val = st.session_state.get('min_value', 0)
        st.metric("Minimum Value", f"{min_val}/1023", delta=None, label_visibility="visible")
    
    with stat_col2:
        avg_val = st.session_state.get('avg_value', new_signal)
        st.metric("Average Value", f"{avg_val}/1023", delta=None, label_visibility="visible")
    
    with stat_col3:
        max_val = st.session_state.get('max_value', 1023)
        st.metric("Maximum Value", f"{max_val}/1023", delta=None, label_visibility="visible")
    
    st.markdown("")
    
    # Status boxes with better layout
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="neon-box-info" style="text-align: center;">
            <b>Brainwave State</b><br>
            <span style="font-size: 1.6rem; color: #00ff88;">""" + ("🟢" if status == "relaxed" else "🟡" if status == "moderate" else "🔴") + """</span><br>
            <span style="font-size: 1rem; color: #e0e0e0;">""" + ("Normal" if status == "relaxed" else "Moderate" if status == "moderate" else "Elevated") + """</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="neon-box-info" style="text-align: center;">
            <b>Classification</b><br>
            <span style="font-size: 1.4rem; color: #00ccff;">""" + ("Relaxed" if status == "relaxed" else "Moderate" if status == "moderate" else "Stressed") + """</span><br>
            <span style="font-size: 0.9rem; color: #ffc800;">Threshold: """+("< 400" if status == "relaxed" else "400-700" if status == "moderate" else "> 700")+"""</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="neon-box-info" style="text-align: center;">
            <b>Session Samples</b><br>
            <span style="font-size: 1.6rem; color: #00ccff;">{len(st.session_state.signal_history)}</span><br>
            <span style="font-size: 0.9rem; color: #e0e0e0;">readings recorded</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("")
    st.markdown("")
    
    # Status alerts using Streamlit's built-in functions - more prominent
    if status == "relaxed":
        st.success("✅ **Optimal State** - Your brainwave activity is in the healthy range. Continue with current activities.", icon="✅")
    elif status == "moderate":
        st.warning("⚠️ **Moderate Activity** - Your neural patterns show moderate activation. Continue monitoring for changes.", icon="⚠")
    else:
        st.error("❌ **Elevated Stress** - Abnormal neural pattern detected. Consider taking a break and practicing relaxation techniques.", icon="🚫")
    
    st.markdown("---")
    
    # Enhanced Statistics panel
    if len(st.session_state.signal_history) > 0:
        st.markdown("<h3 style='text-align: center; color: #00ff88;'>📊 Session Analytics</h3>", unsafe_allow_html=True)
        
        history_array = np.array(list(st.session_state.signal_history))
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("🔝 Peak Signal", f"{int(history_array.max())}")
        
        with col2:
            st.metric("🔻 Min Signal", f"{int(history_array.min())}")
        
        with col3:
            st.metric("📈 Avg Signal", f"{int(history_array.mean())}")
        
        with col4:
            st.metric("📊 Std Dev", f"{history_array.std():.1f}")
        
        st.markdown("")
        
        # Additional analytics
        relaxed_count = sum(1 for v in history_array if v < 400)
        moderate_count = sum(1 for v in history_array if 400 <= v <= 700)
        stress_count = sum(1 for v in history_array if v > 700)
        total = len(history_array)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            pct = (relaxed_count / total * 100) if total > 0 else 0
            st.markdown(f"""
            <div class="neon-box-success" style="text-align: center; padding: 1rem;">
                <b style="color: #00ff88;">🟢 Relaxed</b><br>
                <span style="font-size: 1.4rem; color: #00ff88;">{relaxed_count}</span><br>
                <span style="font-size: 0.9rem; color: #e0e0e0;">{pct:.1f}% of session</span>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            pct = (moderate_count / total * 100) if total > 0 else 0
            st.markdown(f"""
            <div class="neon-box-warning" style="text-align: center; padding: 1rem;">
                <b style="color: #ffc800;">🟡 Moderate</b><br>
                <span style="font-size: 1.4rem; color: #ffc800;">{moderate_count}</span><br>
                <span style="font-size: 0.9rem; color: #e0e0e0;">{pct:.1f}% of session</span>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            pct = (stress_count / total * 100) if total > 0 else 0
            st.markdown(f"""
            <div class="neon-box-danger" style="text-align: center; padding: 1rem;">
                <b style="color: #ff0044;">🔴 Stressed</b><br>
                <span style="font-size: 1.4rem; color: #ff0044;">{stress_count}</span><br>
                <span style="font-size: 0.9rem; color: #e0e0e0;">{pct:.1f}% of session</span>
            </div>
            """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# AUTO-REFRESH FOR MONITORING MODE
# ═══════════════════════════════════════════════════════════════════════════

# Use Streamlit's built-in refresh capability for monitoring mode
if st.session_state.app_mode == "monitoring":
    time.sleep(1.5)  # Reduced from 2 to 1.5 seconds for faster updates
    st.rerun()
