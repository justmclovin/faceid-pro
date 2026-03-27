#!/bin/bash

echo "╔════════════════════════════════════════════════════════════╗"
echo "║          FaceID Pro - Setup & Installation                ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "✅ Found Python $PYTHON_VERSION"
echo ""

echo "📦 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Installation complete!"
echo ""
echo "🚀 Start the application:"
echo "   python3 app.py"
echo ""
echo "📖 Then open: http://localhost:5000"
echo ""
echo "Optional: Download face landmark model for better accuracy:"
echo "   wget http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2"
echo "   bunzip2 shape_predictor_68_face_landmarks.dat.bz2"
echo "   mv shape_predictor_68_face_landmarks.dat detection/models/"
echo ""
