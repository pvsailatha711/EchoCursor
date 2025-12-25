# Contributing to EchoCursor

First off, thank you for considering contributing to EchoCursor! 🎉

It's people like you that make EchoCursor such a great tool. We welcome contributions from everyone, whether you're fixing a typo, adding a feature, or improving documentation.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Commit Guidelines](#commit-guidelines)
- [Pull Request Process](#pull-request-process)
- [Testing](#testing)
- [Documentation](#documentation)

---

## 📜 Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please be respectful and constructive in your interactions.

### Our Standards

**Positive behavior includes:**
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

**Unacceptable behavior includes:**
- Harassment, trolling, or insulting comments
- Public or private harassment
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

---

## 🤝 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates.

**When reporting a bug, include:**
- **Description**: Clear description of the issue
- **Steps to Reproduce**: Detailed steps to reproduce the behavior
- **Expected Behavior**: What you expected to happen
- **Actual Behavior**: What actually happened
- **Environment**: OS, Python version, EchoCursor version
- **Logs**: Any error messages or logs
- **Screenshots**: If applicable

**Bug Report Template:**
```markdown
**Description**
A clear description of the bug.

**To Reproduce**
1. Go to '...'
2. Click on '...'
3. Speak '...'
4. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g., Windows 11]
- Python Version: [e.g., 3.10.0]
- EchoCursor Version: [e.g., 1.0.0]

**Additional context**
Any other context about the problem.
```

### Suggesting Features

We love feature suggestions! Before suggesting, check if it's already been proposed.

**When suggesting a feature, include:**
- **Use Case**: Why is this feature needed?
- **Proposed Solution**: How should it work?
- **Alternatives**: Other solutions you've considered
- **Examples**: Similar features in other tools

**Feature Request Template:**
```markdown
**Is your feature request related to a problem?**
A clear description of the problem.

**Describe the solution you'd like**
A clear description of what you want to happen.

**Describe alternatives you've considered**
Other solutions or features you've considered.

**Additional context**
Any other context, screenshots, or examples.
```

### Contributing Code

We welcome code contributions! Here's how to get started:

1. **Fork the repository**
2. **Create a branch** for your feature
3. **Make your changes**
4. **Test thoroughly**
5. **Submit a pull request**

---

## 🛠️ Development Setup

### Prerequisites

- Python 3.8 or higher
- Git
- Text editor or IDE
- Microphone for testing

### Setup Steps

1. **Fork and Clone**
```bash
git clone https://github.com/YOUR_USERNAME/echocursor.git
cd echocursor
```

2. **Create Virtual Environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Run Tests**
```bash
python test_setup.py
```

5. **Run Application**
```bash
python echocursor.py
```

### Development Tools

**Recommended:**
- **IDE**: VS Code, PyCharm
- **Linter**: pylint, flake8
- **Formatter**: black, autopep8
- **Type Checker**: mypy

**VS Code Extensions:**
- Python
- Pylance
- Python Docstring Generator

---

## 📝 Coding Standards

### Python Style Guide

We follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) with some modifications:

**Key Points:**
- Use 4 spaces for indentation (no tabs)
- Maximum line length: 100 characters
- Use descriptive variable names
- Add docstrings to all functions/classes
- Use type hints where appropriate

**Example:**
```python
def transcribe_audio(audio_data: bytes, language: str = 'auto') -> str:
    """
    Transcribe audio data to text.
    
    Args:
        audio_data: Raw audio bytes in PCM format
        language: Language code or 'auto' for detection
        
    Returns:
        Transcribed text string
        
    Raises:
        TranscriptionError: If transcription fails
    """
    # Implementation here
    pass
```

### Code Organization

**Module Structure:**
```python
# Standard library imports
import os
import sys

# Third-party imports
import numpy as np
from faster_whisper import WhisperModel

# Local imports
from src.config_manager import ConfigManager

# Constants
DEFAULT_SAMPLE_RATE = 16000

# Classes
class MyClass:
    pass

# Functions
def my_function():
    pass

# Main execution
if __name__ == "__main__":
    main()
```

### Documentation

**Docstring Format:**
```python
def function_name(param1: type, param2: type) -> return_type:
    """
    Brief description of function.
    
    Longer description if needed. Explain the purpose,
    behavior, and any important details.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ExceptionType: When this exception is raised
        
    Example:
        >>> function_name("test", 123)
        "result"
    """
```

---

## 💬 Commit Guidelines

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(transcription): add support for custom vocabulary

Add ability to define custom vocabulary for better
transcription accuracy in domain-specific contexts.

Closes #123
```

```
fix(hotkey): resolve conflict with system shortcuts

Modified hotkey detection to avoid conflicts with
Windows system shortcuts.

Fixes #456
```

### Commit Best Practices

- Write clear, concise commit messages
- Use present tense ("add feature" not "added feature")
- Reference issues and PRs when applicable
- Keep commits focused (one logical change per commit)
- Test before committing

---

## 🔀 Pull Request Process

### Before Submitting

1. **Update your fork**
```bash
git fetch upstream
git merge upstream/main
```

2. **Create feature branch**
```bash
git checkout -b feature/your-feature-name
```

3. **Make changes and commit**
```bash
git add .
git commit -m "feat: your feature description"
```

4. **Push to your fork**
```bash
git push origin feature/your-feature-name
```

### PR Template

```markdown
## Description
Brief description of changes.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe how you tested your changes.

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] No new warnings generated
- [ ] Tests added/updated
- [ ] All tests pass

## Screenshots (if applicable)
Add screenshots to demonstrate changes.

## Related Issues
Closes #(issue number)
```

### Review Process

1. **Automated checks** must pass
2. **Code review** by maintainer
3. **Testing** by maintainer
4. **Approval** and merge

**Review criteria:**
- Code quality and style
- Functionality and correctness
- Test coverage
- Documentation completeness
- Performance impact

---

## 🧪 Testing

### Running Tests

```bash
# Run setup test
python test_setup.py

# Run demo
python demo.py

# Manual testing
python echocursor.py
```

### Test Coverage

**Areas to test:**
- Audio recording
- Transcription accuracy
- Hotkey functionality
- Text insertion
- Voice commands
- Settings persistence
- Error handling

### Writing Tests

**Test structure:**
```python
import unittest

class TestTranscription(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures"""
        self.engine = TranscriptionEngine(config)
    
    def test_basic_transcription(self):
        """Test basic transcription functionality"""
        audio_data = load_test_audio()
        result = self.engine.transcribe(audio_data)
        self.assertIsNotNone(result)
        self.assertGreater(len(result), 0)
    
    def tearDown(self):
        """Clean up after tests"""
        pass
```

---

## 📚 Documentation

### Documentation Types

1. **Code Comments**: Explain complex logic
2. **Docstrings**: Document functions/classes
3. **README**: User-facing documentation
4. **Architecture**: Technical documentation
5. **Examples**: Usage examples

### Documentation Standards

- Write clear, concise documentation
- Use proper grammar and spelling
- Include examples where helpful
- Keep documentation up-to-date with code
- Use markdown formatting

### Documentation Locations

- `README.md`: Main documentation
- `ARCHITECTURE.md`: Technical details
- `EXAMPLES.md`: Usage examples
- `TROUBLESHOOTING.md`: Common issues
- Code comments: Inline documentation

---

## 🏆 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

---

## 📞 Getting Help

**Need help?**
- Check existing documentation
- Search closed issues
- Ask in discussions
- Contact maintainers

**Communication channels:**
- GitHub Issues: Bug reports and features
- GitHub Discussions: Questions and ideas
- Email: For private matters

---

## 🎯 Priority Areas

**We especially welcome contributions in:**
- Cross-platform testing (Mac, Linux)
- Language-specific improvements
- Performance optimizations
- UI/UX enhancements
- Documentation improvements
- Test coverage
- Accessibility features

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to EchoCursor!** 🎤✨

Your contributions make this project better for everyone.

