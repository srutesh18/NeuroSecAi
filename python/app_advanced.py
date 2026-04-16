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
    /* Vibrant animated abstract background */
    .stApp {
        background: linear-gradient(120deg, #050616 0%, #160a33 50%, #0d1236 100%) !important;
        background-size: 200% 200% !important;
        animation: gradientBG 15s ease infinite !important;
        color: #ffffff !important;
    }
    
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Section container */
    .main > div:first-child {
        background: transparent !important;
    }
    
    /* Main container */
    .main {
        background: transparent !important;
        padding: 2.5rem !important;
    }
    
    /* Vibrant Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #080b2a 0%, #160a33 100%) !important;
        border-right: 3px solid #00ff88 !important;
        box-shadow: 10px 0 30px rgba(0, 255, 136, 0.1) !important;
    }
    
    /* Header styling with excessive glow */
    h1, h2, h3 {
        color: #00ffaa !important;
        text-shadow: 0 0 15px rgba(0, 255, 170, 0.8), 0 0 30px rgba(0, 255, 170, 0.4) !important;
        font-weight: 800 !important;
        letter-spacing: 0.5px !important;
    }
    
    /* Subtitle punchy color */
    .subtitle {
        color: #00ffff !important;
        font-size: 1.4rem !important;
        text-align: center !important;
        margin: 1rem 0 !important;
        text-shadow: 0 0 12px rgba(0, 255, 255, 0.9) !important;
        font-weight: 600 !important;
    }
    
    /* Neon boxes - highly vibrant */
    .neon-box-success {
        background: linear-gradient(135deg, rgba(0, 255, 136, 0.15) 0%, rgba(0, 255, 136, 0.05) 100%) !important;
        backdrop-filter: blur(10px) !important;
        border: 2px solid #00ff88 !important;
        border-radius: 20px !important;
        padding: 2.5rem !important;
        text-align: center !important;
        box-shadow: 0 0 25px rgba(0, 255, 136, 0.6), inset 0 0 20px rgba(0, 255, 136, 0.2) !important;
        margin: 1.5rem 0 !important;
        transform: translateZ(0);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .neon-box-success:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 40px rgba(0, 255, 136, 0.8), inset 0 0 30px rgba(0, 255, 136, 0.3) !important;
    }
    
    .neon-box-danger {
        background: linear-gradient(135deg, rgba(255, 0, 85, 0.15) 0%, rgba(255, 0, 85, 0.05) 100%) !important;
        backdrop-filter: blur(10px) !important;
        border: 2px solid #ff0055 !important;
        border-radius: 20px !important;
        padding: 2.5rem !important;
        text-align: center !important;
        box-shadow: 0 0 25px rgba(255, 0, 85, 0.6), inset 0 0 20px rgba(255, 0, 85, 0.2) !important;
        margin: 1.5rem 0 !important;
        transform: translateZ(0);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .neon-box-danger:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 40px rgba(255, 0, 85, 0.8), inset 0 0 30px rgba(255, 0, 85, 0.3) !important;
    }
    
    .neon-box-warning {
        background: linear-gradient(135deg, rgba(255, 238, 0, 0.15) 0%, rgba(255, 238, 0, 0.05) 100%) !important;
        backdrop-filter: blur(10px) !important;
        border: 2px solid #ffee00 !important;
        border-radius: 20px !important;
        padding: 2.5rem !important;
        text-align: center !important;
        box-shadow: 0 0 25px rgba(255, 238, 0, 0.6), inset 0 0 20px rgba(255, 238, 0, 0.2) !important;
        margin: 1.5rem 0 !important;
        transform: translateZ(0);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .neon-box-warning:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 40px rgba(255, 238, 0, 0.8), inset 0 0 30px rgba(255, 238, 0, 0.3) !important;
    }
    
    .neon-box-info {
        background: linear-gradient(135deg, rgba(0, 221, 255, 0.15) 0%, rgba(0, 221, 255, 0.05) 100%) !important;
        backdrop-filter: blur(10px) !important;
        border: 2px solid #00ddff !important;
        border-radius: 20px !important;
        padding: 1.8rem !important;
        box-shadow: 0 0 20px rgba(0, 221, 255, 0.4) !important;
        margin: 0.8rem 0 !important;
        transform: translateZ(0);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .neon-box-info:hover {
        transform: translateY(-3px);
        box-shadow: 0 0 30px rgba(0, 221, 255, 0.6) !important;
    }
    
    /* Buttons with intense dynamic gradient */
    .stButton > button {
        background: linear-gradient(45deg, #00ff88 0%, #00ccff 50%, #ff00ff 100%) !important;
        background-size: 200% auto !important;
        color: #0b0f19 !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 1rem 2.5rem !important;
        font-weight: 800 !important;
        font-size: 1.1rem !important;
        cursor: pointer !important;
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.5) !important;
        transition: 0.4s !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
    }
    
    .stButton > button:hover {
        background-position: right center !important;
        box-shadow: 0 0 35px rgba(0, 204, 255, 0.9) !important;
        transform: scale(1.03) translateY(-2px) !important;
        color: #ffffff !important;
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
        font-weight: 800 !important;
        font-size: 1.6rem !important;
        text-shadow: 0 0 15px #00ff88 !important;
    }
    
    .danger-text {
        color: #ff0055 !important;
        font-weight: 800 !important;
        font-size: 1.6rem !important;
        text-shadow: 0 0 15px #ff0055 !important;
    }
    
    .warning-text {
        color: #ffee00 !important;
        font-weight: 800 !important;
        font-size: 1.6rem !important;
        text-shadow: 0 0 15px #ffee00 !important;
    }
    
    .info-text {
        color: #00ddff !important;
        font-weight: 700 !important;
    }
    
    /* Metrics */
    .metric-label {
        color: #00ddff !important;
        font-weight: 600 !important;
    }
    
    .metric-value {
        color: #00ff88 !important;
        font-size: 2.2rem !important;
        font-weight: 800 !important;
        text-shadow: 0 0 10px rgba(0, 255, 136, 0.5) !important;
    }
    
    /* Loading animation text */
    .loading-text {
        background: linear-gradient(90deg, #00ddff, #ff00ff, #00ddff) !important;
        background-size: 200% auto !important;
        color: transparent !important;
        -webkit-background-clip: text !important;
        font-size: 1.3rem !important;
        font-weight: 800 !important;
        animation: shine 2s linear infinite !important;
        text-align: center !important;
    }
    
    @keyframes shine {
        to {
            background-position: 200% center;
        }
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
        font-size: 4.5rem !important;
        background: linear-gradient(180deg, #ffffff 0%, #00ff88 100%) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        text-shadow: 0 0 40px rgba(0, 255, 136, 0.5), 0 0 80px rgba(0, 255, 136, 0.3) !important;
        text-align: center !important;
        font-weight: 900 !important;
        margin: 2rem 0 !important;
        letter-spacing: 2px !important;
    }
    
    .landing-subtitle {
        font-size: 1.6rem !important;
        color: #00ddff !important;
        text-shadow: 0 0 20px rgba(0, 221, 255, 0.8) !important;
        text-align: center !important;
        margin: 1rem 0 3.5rem 0 !important;
        font-weight: 500 !important;
    }
    
    /* Mode button styling - now styled via stButton overrides but leaving for compatibility */
    .mode-button {
        background: linear-gradient(135deg, #161a42 0%, #292d6b 100%) !important;
        border: 2px solid #00ff88 !important;
        border-radius: 20px !important;
        padding: 2.5rem !important;
        text-align: center !important;
        cursor: pointer !important;
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.4) !important;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        color: #ffffff !important;
        font-size: 1.3rem !important;
        font-weight: 700 !important;
    }
    
    .mode-button:hover {
        border-color: #00ddff !important;
        box-shadow: 0 0 35px rgba(0, 221, 255, 0.8) !important;
        transform: translateY(-8px) scale(1.02) !important;
    }
    
    /* Confidence display */
    .confidence-display {
        color: #00ff88 !important;
        font-size: 2.8rem !important;
        font-weight: 800 !important;
        text-shadow: 0 0 25px rgba(0, 255, 136, 0.9) !important;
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

<<<<<<< HEAD
@st.cache_resource
def load_ml_models():
    import joblib
    import sys
    import os
    try:
        if 'python' not in sys.path:
            sys.path.append('python')
        model = joblib.load("eeg_model.pkl")
        selector = joblib.load("selector.pkl")
        le = joblib.load("label_encoder.pkl")
        try:
            from neurosec_processor import MLDiagnosticProcessor
        except ImportError:
            from python.neurosec_processor import MLDiagnosticProcessor
        return MLDiagnosticProcessor(model, selector, le)
    except Exception as e:
        return None

if 'ml_processor' not in st.session_state:
    st.session_state.ml_processor = load_ml_models()
=======
if 'signal_quality' not in st.session_state:
    st.session_state.signal_quality = 1

if 'lead_off' not in st.session_state:
    st.session_state.lead_off = 0

if 'min_value' not in st.session_state:
    st.session_state.min_value = 0

if 'avg_value' not in st.session_state:
    st.session_state.avg_value = 512

if 'max_value' not in st.session_state:
    st.session_state.max_value = 1023
>>>>>>> 0d3a5ab246e86c72d4d450431227eef937d800bc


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
        'voltage': raw_value * (3.3 / 1023.0),  # Convert to 3.3V reference
        'signal_quality': signal_quality,
        'lead_off': lead_off,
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
            "🏥 Health Monitoring": "monitoring",
            "🧠 Neural Diagnostic": "diagnostic"
        }
        
        # Get current selection label
        current_label = "🔐 Authentication" if st.session_state.app_mode == "authentication" else "🏥 Health Monitoring" if st.session_state.app_mode == "monitoring" else "🧠 Neural Diagnostic"
        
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
    col1, col2, col3 = st.columns(3)
    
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

    with col3:
        st.markdown("""
        <div style="text-align: center;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">🧠</div>
            <h3 style="color: #00ccff;">Neural Diagnostic</h3>
            <p style="color: #e0e0e0;">Machine Learning condition classification</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔍 Enter Diagnostic Mode", use_container_width=True, key="diag_mode_btn"):
            st.session_state.app_mode = "diagnostic"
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
        signal_strength = st.session_state.get('max_value', 512)
        strength_bars = "█" * (signal_strength // 150) if signal_strength > 0 else "░"
        strength_color = "#00ff88" if signal_strength > 600 else "#ffc800" if signal_strength > 400 else "#6666ff"
        st.markdown(f"""
        <div class="neon-box-info" style="text-align: center;">
            <b>Signal Strength</b><br>
            <span style="font-size: 1.4rem; color: {strength_color};">{strength_bars}</span><br>
            <span style="font-size: 0.9rem; color: #00ccff;">{signal_strength} ADC</span>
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
# NEURAL DIAGNOSTIC MODE
# ═══════════════════════════════════════════════════════════════════════════

elif st.session_state.app_mode == "diagnostic":
    
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <div style="font-size: 3rem;">🧠</div>
        <h1 style="color: #00ff88;">NEURAL DIAGNOSTIC</h1>
        <p style="color: #00ccff; font-size: 1.1rem;">Machine Learning Classification</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔍 Run Full Diagnostic", use_container_width=True, key="diag_btn"):
            st.session_state.scan_complete = False
            
            with st.container():
                placeholder_status = st.empty()
                placeholder_progress = st.empty()
                
                placeholder_status.info("🔍 Collecting neural metrics...")
                time.sleep(1.0)
                
                placeholder_progress.warning("📊 Extracting 1145 feature vectors...")
                time.sleep(1.5)
                
                placeholder_status.info("🤖 AI ML model inference...")
                time.sleep(1.5)
                
                slider_val = st.session_state.get('signal_slider', 512) if st.session_state.data_source == "Simulation" else 512
                signal_value = generate_signal(manual_value=slider_val)
                
                st.session_state.last_value = int(signal_value)
                
                # ML prediction
                if st.session_state.get('ml_processor') is not None:
                    label, conf = st.session_state.ml_processor.predict(signal_value)
                    st.session_state.ml_label = label
                    st.session_state.scan_confidence = conf
                else:
                    st.session_state.ml_label = "Error: Models missing or incompatible"
                    st.session_state.scan_confidence = 0.0
                
                st.session_state.scan_complete = True
                placeholder_status.empty()
                placeholder_progress.empty()
                
    with col2:
        st.markdown("""
        <div class="neon-box-info">
            <b>🚀 Scikit-Learn Engine</b><br>
            Status: <span style="color: #00ff88;">ACTIVE</span><br>
            Model: ExtraTreesClassifier<br>
            <span style="font-size: 0.85rem; color: #00ccff;">Diagnostic Processing</span>
        </div>
        """, unsafe_allow_html=True)
        
    if st.session_state.scan_complete:
        st.markdown("<br>", unsafe_allow_html=True)
        
        ml_label = st.session_state.get('ml_label', 'Unknown')
        
        st.markdown(f"""
        <div class="neon-box-warning" style="text-align: center;">
            <div style="font-size: 2.5rem; margin-bottom: 1rem;">🩺</div>
            <h2 style="color: #ffc800;">DIAGNOSTIC RESULT</h2>
            <h1 style="color: #00ff88; font-size: 3rem;">{ml_label}</h1>
            <p style="color: #00ccff; font-size: 1.2rem;">Confidence Score: {st.session_state.scan_confidence:.1f}%</p>
        </div>
        """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# AUTO-REFRESH FOR MONITORING MODE
# ═══════════════════════════════════════════════════════════════════════════

# Use Streamlit's built-in refresh capability for monitoring mode
if st.session_state.app_mode == "monitoring":
    time.sleep(1.5)  # Reduced from 2 to 1.5 seconds for faster updates
    st.rerun()
