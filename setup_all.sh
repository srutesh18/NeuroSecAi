#!/bin/bash
# NeuroSec AI - Complete Environment Setup
# Sets up Arduino CLI, Python virtual environment, and all dependencies

set -e

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║     NeuroSec AI - Complete Environment Setup                   ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Get project directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

# Step 1: Arduino Setup
echo "Step 1/3: Setting up Arduino CLI..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if ! command -v arduino-cli &> /dev/null; then
    if ! command -v brew &> /dev/null; then
        echo "Installing Homebrew..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    fi
    echo "Installing Arduino CLI..."
    brew install arduino-cli
else
    echo "✓ Arduino CLI already installed"
fi

# Initialize Arduino CLI
if [ ! -d ~/.arduino15 ]; then
    echo "Initializing Arduino CLI..."
    arduino-cli config init
else
    echo "✓ Arduino config already exists"
fi

# Install Arduino core if not present
echo "Installing Arduino AVR core..."
arduino-cli core install arduino:avr 2>/dev/null || echo "✓ Arduino AVR core already installed"

echo ""

# Step 2: Python Virtual Environment
echo "Step 2/3: Setting up Python virtual environment..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
else
    echo "✓ Virtual environment already exists"
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo ""

# Step 3: Python Dependencies
echo "Step 3/3: Installing Python dependencies..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

echo "Upgrading pip..."
pip install --upgrade pip > /dev/null

echo "Installing dependencies from requirements.txt..."
pip install -r python/requirements.txt

echo ""
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║                    ✓ Setup Complete!                          ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

echo "📋 Next Steps:"
echo "  1. Download Arduino IDE: https://www.arduino.cc/en/software"
echo "  2. Install CH340 driver: https://www.wch.cn/downloads"
echo "  3. Connect Arduino Uno via USB"
echo "  4. Run: arduino-cli board list (to find port)"
echo "  5. Update port in: .vscode/tasks.json"
echo ""

echo "🚀 Quick Commands:"
echo "  • Activate env:     source venv/bin/activate"
echo "  • Test simulator:   python3 python/signal_simulator.py"
echo "  • Read serial:      python3 python/eeg_serial_reader.py"
echo "  • Find Arduino:     python3 python/find_arduino.py"
echo ""

# Show serial ports
echo "🔌 Available Ports (connect Arduino first):"
arduino-cli board list || echo "   No boards detected. Connect Arduino via USB."

echo ""
