# Contributing to Twitter Auto-Comment System

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## Code of Conduct

- Be respectful and constructive
- Follow Twitter's Terms of Service
- Do not use this tool for spam or harassment
- Keep discussions professional

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- System information (OS, Python version, browser version)
- Relevant log files

### Suggesting Features

Feature suggestions are welcome! Please include:
- Clear description of the feature
- Use case and benefits
- Possible implementation approach

### Code Contributions

1. **Fork the repository**

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Update documentation as needed

4. **Test your changes**
   - Ensure all existing functionality still works
   - Test on Windows 11 if possible
   - Check with different browsers

5. **Commit your changes**
   ```bash
   git commit -m "Add: brief description of changes"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**

## Development Setup

### Prerequisites
- Python 3.8+
- Git
- Chrome/Firefox/Edge browser

### Setup Steps

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/twitter-auto-comment.git
   cd twitter-auto-comment
   ```

2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements-dev.txt
   ```

4. Create config file:
   ```bash
   cp config.example.json config.json
   # Edit config.json with your test credentials
   ```

## Code Style

### Python Style Guide

- Follow PEP 8
- Use 4 spaces for indentation
- Maximum line length: 100 characters
- Use descriptive variable names

### Docstrings

Use Google-style docstrings:

```python
def function_name(param1: str, param2: int) -> bool:
    """
    Brief description of function
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ExceptionType: When this exception is raised
    """
    pass
```

### Logging

Use module-level loggers:

```python
import logging

logger = logging.getLogger("TwitterAutoComment.ModuleName")

# Usage
logger.info("Informational message")
logger.warning("Warning message")
logger.error("Error message", exc_info=True)
```

### Error Handling

Always handle exceptions properly:

```python
try:
    # Your code here
    pass
except SpecificException as e:
    logger.error(f"Specific error occurred: {e}")
    return False
except Exception as e:
    logger.error(f"Unexpected error: {e}", exc_info=True)
    return False
finally:
    # Cleanup code
    pass
```

## Testing

### Manual Testing

Before submitting a PR:

1. Test with Selenium mode
2. Test with API mode (if applicable)
3. Test on Windows 11 (if possible)
4. Test with different browsers
5. Test error scenarios

### Test Checklist

- [ ] Configuration loading works
- [ ] Login succeeds
- [ ] Image upload works
- [ ] Comment posting succeeds
- [ ] Scheduler runs correctly
- [ ] Logs are generated properly
- [ ] Errors are handled gracefully

## Project Structure

```
twitter-auto-comment/
├── main.py                 # Entry point
├── src/                    # Source code
│   ├── config_loader.py    # Config management
│   ├── logger_setup.py     # Logging setup
│   ├── twitter_api_client.py
│   ├── twitter_selenium_client.py
│   ├── comment_executor.py
│   └── scheduler.py
├── data/                   # User data
├── logs/                   # Log files
└── docs/                   # Documentation
```

## Documentation

### User Documentation

- Write in clear, simple language
- Provide examples
- Include screenshots when helpful
- Keep Chinese documentation updated (for target users)

### Code Documentation

- Comment complex logic
- Update docstrings
- Keep README up to date

## Version Control

### Commit Messages

Use conventional commit format:

```
type(scope): brief description

Detailed explanation (optional)

Breaking changes (optional)
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Test additions/changes
- `chore`: Maintenance tasks

Examples:
```
feat(scheduler): add support for weekly scheduling
fix(selenium): resolve login timeout issue
docs(readme): update installation instructions
```

### Branch Naming

- Feature: `feature/description`
- Bug fix: `fix/description`
- Documentation: `docs/description`
- Refactoring: `refactor/description`

## Pull Request Guidelines

### PR Description

Include:
- What changes were made
- Why the changes were needed
- How to test the changes
- Any breaking changes
- Related issues

### PR Checklist

- [ ] Code follows project style guidelines
- [ ] Documentation updated
- [ ] Manual testing completed
- [ ] No breaking changes (or documented)
- [ ] Commit messages are clear

## Areas for Contribution

### High Priority

- [ ] Enhanced error handling
- [ ] Better anti-detection measures
- [ ] Support for multiple accounts
- [ ] GUI interface
- [ ] Docker support

### Medium Priority

- [ ] More scheduling options
- [ ] Video upload support
- [ ] Comment templates
- [ ] Notification system
- [ ] Statistics dashboard

### Low Priority

- [ ] macOS/Linux optimization
- [ ] Proxy support
- [ ] Database integration
- [ ] Web interface

## Questions?

If you have questions about contributing:
- Open an issue with the "question" label
- Provide context and details

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing! 🎉
