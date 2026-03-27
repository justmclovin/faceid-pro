# Contributing to FaceID Pro

Thanks for your interest! Here's how to contribute.

## Getting Started

1. Fork the repository
2. Clone: `git clone https://github.com/justmclovin/faceid-pro.git`
3. Create branch: `git checkout -b feature/your-feature`
4. Install dev dependencies: `pip install -r requirements.txt`

## Development Setup

```bash
cd faceid-pro
python3 -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Project Structure

```
faceid-pro/
├── app.py                  # Main Flask app
├── detection/              # Core AI modules
│   ├── face_detector.py
│   ├── emotion_detector.py
│   ├── age_gender_detector.py
│   └── liveness_detector.py
├── app/
│   ├── static/            # CSS/JS
│   └── templates/         # HTML
└── tests/                 # Unit tests
```

## Areas for Contribution

### High Priority
- [ ] Improve emotion detection accuracy
- [ ] Better anti-spoofing algorithms
- [ ] Add unit tests
- [ ] Face recognition (identify people)
- [ ] Mobile responsive UI

### Medium Priority
- [ ] Docker containerization
- [ ] REST API documentation
- [ ] Multi-language support
- [ ] Performance optimizations
- [ ] Better error handling

### Low Priority
- [ ] Dark/Light theme toggle
- [ ] Recording functionality
- [ ] Cloud deployment guides
- [ ] CI/CD pipeline

## Code Style

- Follow PEP 8
- Use type hints
- Add docstrings to functions
- Keep functions focused and small

Example:
```python
def detect_emotion(self, face_roi: np.ndarray) -> str:
    """
    Detect emotion from face region of interest.
    
    Args:
        face_roi: Face region as numpy array
        
    Returns:
        Emotion label (Happy, Sad, etc.)
    """
    # Implementation
```

## Testing

```bash
# Run tests (when available)
python -m pytest tests/

# Test specific module
python -m pytest tests/test_face_detector.py
```

## Submitting Changes

1. Test thoroughly
2. Update README if adding features
3. Commit: `git commit -m "Add: emotion detection improvement"`
4. Push: `git push origin feature/your-feature`
5. Open Pull Request

## Bug Reports

Include:
- Python version
- Operating system
- Error traceback
- Steps to reproduce

## Questions?

Open an issue or discussion!

---

**Made with ⚡ by justmclovin**
