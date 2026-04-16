#!/bin/bash
# NeuroSec AI - Arduino Environment Installer
# Installs Arduino CLI and configures environment

set -e

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║      NeuroSec AI - Arduino CLI & Environment Setup             ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "📦 Installing Homebrew (required for Arduino CLI)..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

# Install Arduino CLI
if ! command -v arduino-cli &> /dev/null; then
    echo "📦 Installing Arduino CLI via Homebrew..."
    brew install arduino-cli
else
    echo "✓ Arduino CLI already installed"
fi

# Create Arduino config directory
mkdir -p ~/.arduino15

# Initialize Arduino CLI
echo "⚙️  Initializing Arduino CLI..."
arduino-cli config init --overwrite

# Add Arduino core (AVR board support - Arduino Uno)
echo "📥 Installing Arduino AVR core (for Arduino Uno)..."
arduino-cli core install arduino:avr

# List detected serial ports
echo ""
echo "🔌 Available Serial Ports:"
arduino-cli board list || echo "  No Arduino boards detected yet"

echo ""
echo "✓ Setup Complete!"
echo ""
echo "Next Steps:"
echo "  1. Connect Arduino Uno via USB"
echo "  2. Run: arduino-cli board list"
echo "  3. In VS Code, update the port in .vscode/tasks.json"
echo "  4. Run: Cmd + Shift + B (to verify code)"
echo "  5. Run: Tasks → Arduino: Upload"
echo ""
