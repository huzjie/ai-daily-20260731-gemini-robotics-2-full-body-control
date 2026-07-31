# Contributing to Gemini Robotics 2 Toolkit

Thank you for your interest in contributing! This document provides guidelines and information.

## Code of Conduct

Please be respectful and constructive in all interactions.

## How to Contribute

### Reporting Bugs

1. Check existing issues first
2. Use the bug report template
3. Include:
   - Clear description
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details
   - Code samples if applicable

### Suggesting Features

1. Check existing feature requests
2. Use the feature request template
3. Explain the use case and benefits

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Write tests for new functionality
4. Ensure all tests pass: `pytest`
5. Follow code style guidelines
6. Commit with clear messages
7. Push and create a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/ai-daily-20260731-gemini-robotics-2-full-body-control.git
cd ai-daily-20260731-gemini-robotics-2-full-body-control

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
pip install -e .

# Install dev dependencies
pip install pytest pytest-cov black flake8 mypy

# Run tests
pytest

# Run linting
black src/ tests/
flake8 src/ tests/
mypy src/
```

## Code Style

- Follow PEP 8
- Use type hints
- Write docstrings (Google style)
- Maximum line length: 100 characters
- Use `black` for formatting

Example:
```python
def function_name(param1: int, param2: str) -> bool:
    """
    Brief description of function.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    
    Raises:
        ValueError: When parameter is invalid
    """
    pass
```

## Testing

- Write tests for all new functionality
- Maintain or improve code coverage
- Test edge cases and error conditions
- Use descriptive test names

Example:
```python
def test_robot_connect_success():
    """Test successful robot connection."""
    robot = Robot(name="TestBot")
    result = robot.connect()
    assert result is True
    assert robot.state == RobotState.IDLE
```

## Documentation

- Update docstrings for all public functions/classes
- Update README.md if adding features
- Add examples for new functionality
- Keep documentation in sync with code

## Commit Messages

Use conventional commits:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `test:` Test additions/changes
- `refactor:` Code refactoring
- `chore:` Maintenance tasks

Example:
```
feat: add collision detection to motion planner

Implemented sphere-based collision detection with configurable
safety margins. Added unit tests and documentation.
```

## Review Process

1. All PRs require at least 1 review
2. CI must pass (tests, linting, type checking)
3. Address review comments
4. Maintainer will merge after approval

## Questions?

Open an issue or contact the maintainers.

Thank you for contributing! 🚀
