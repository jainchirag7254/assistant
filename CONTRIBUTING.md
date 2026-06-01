# Contributing to ARIA

Thank you for your interest in contributing to ARIA! This document provides guidelines and instructions for contributing.

## 🎯 Our Values

- **Privacy First**: All processing should be local where possible
- **Openness**: Code should be readable and well-documented
- **User Agency**: Users should always understand what ARIA is doing
- **Quality**: High standards for code, memory, and user experience

## 🤝 Ways to Contribute

### 1. **Create New Skills**
Skills are markdown-based intelligence modules. Creating a new skill:
1. Create a folder: `skills/your_skill/`
2. Create `SKILL.md` with detailed instructions
3. Test it with real use cases
4. Submit PR with documentation

Example skill structure:
```markdown
# Your Skill Name
## Purpose
What this skill does

## When to Use
When should ARIA use this skill?

## Instructions
Step-by-step instructions

## Tools Required
What tools does this need?

## Examples
Real examples of usage

## Success Criteria
How to know if it worked
```

### 2. **Build New Tools**
Tools allow ARIA to interact with the world. To add a tool:
1. Create file: `tools/your_tool.py`
2. Implement with permission checks
3. Register in permission system
4. Add to MCP server
5. Test cross-platform

Requirements for tools:
- Must be open source or free
- Must ask for permission before use
- Must work on Windows + macOS + Linux
- Must have clear docstrings

### 3. **Improve Agents**
Agents are the decision-makers. To improve an agent:
1. Find the agent in `agents/`
2. Improve system prompt, tool access, or logic
3. Test with real conversations
4. Update memory interaction patterns
5. Run tests

### 4. **Enhance Memory System**
Memory is core to ARIA. Improvements:
- Better compression algorithms
- Smarter retrieval methods
- New memory types
- Improved markdown formats

### 5. **Contribute Documentation**
- Fix typos
- Add examples
- Clarify instructions
- Create tutorials
- Add architecture diagrams

### 6. **Report Bugs**
Found an issue?
1. Check if already reported
2. Create detailed issue with:
   - System info (OS, Python version)
   - Reproducible steps
   - Error logs
   - Expected vs actual behavior

### 7. **Suggest Features**
Have an idea?
1. Open discussion first (don't go straight to PR)
2. Explain use case
3. Design briefly
4. Get feedback before implementing

## 📋 Development Setup

### 1. Clone Repository
```bash
git clone https://github.com/aria-os/aria
cd aria
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Development Dependencies
```bash
pip install -r requirements.txt
pip install pytest pytest-cov black flake8 mypy
```

### 4. Configure Environment
```bash
cp .env.example .env
# Add your Claude API key
```

### 5. Run Tests
```bash
pytest tests/
pytest tests/ --cov=aria  # With coverage
```

## 🎨 Code Standards

### Python (PEP 8 Strict)
```python
"""
Module docstring.
Describe what this module does.
"""

def function_name(param1: str, param2: int) -> bool:
    """
    Clear docstring.
    
    Args:
        param1: Description of param
        param2: Description of param
        
    Returns:
        Description of return value
        
    Raises:
        ValueError: When this might happen
    """
    pass
```

### Formatting
```bash
# Format code
black aria/

# Check style
flake8 aria/

# Type checking
mypy aria/

# Sort imports
isort aria/
```

### Requirements
- Clear, concise comments
- Docstrings on all public functions
- Type hints on all functions
- Cross-platform compatibility
- No hardcoded paths (use pathlib)
- No API keys in code
- Graceful error handling

## 📝 Commit Messages

Use clear, descriptive commit messages:

```
feat: add emotion-aware response adaptation
- Implement emotion detection in psychology agent
- Adjust tone based on user's psychological profile
- Add tests for emotional adaptation

fix: correct memory file path on Windows
- Use pathlib.Path for cross-platform compatibility
- Resolve issue #123

docs: clarify skill creation process
- Add examples to SKILL.md creation guide
- Improve docstrings in skills_engine

test: add 15 tests for memory compression
- Coverage increased from 73% to 87%
```

Types: `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `chore`

## 🔄 Pull Request Process

1. **Fork & Branch**
   ```bash
   git checkout -b feat/your-feature
   ```

2. **Make Changes**
   - Follow code standards
   - Add tests
   - Update documentation

3. **Commit & Push**
   ```bash
   git push origin feat/your-feature
   ```

4. **Open PR**
   - Clear title and description
   - Link related issues
   - Describe testing done
   - Note any breaking changes

5. **Address Review Comments**
   - Respond respectfully to feedback
   - Make requested changes
   - Push updates to same branch

6. **Merge**
   - Maintainer will merge when approved
   - Update main branch regularly

## 🧪 Testing

### Test Structure
```python
import pytest
from aria.memory_engine.reader import read_memory

def test_read_memory_returns_content():
    """Test that read_memory returns file content."""
    content = read_memory("core", "identity.md")
    assert isinstance(content, str)
    assert len(content) > 0
```

### Running Tests
```bash
# Run all tests
pytest

# Run specific file
pytest tests/test_memory.py

# Run specific test
pytest tests/test_memory.py::test_read_memory_returns_content

# With coverage
pytest --cov=aria tests/

# Verbose output
pytest -v
```

### Coverage Standards
- Minimum 80% coverage
- All public functions tested
- Error cases tested
- Integration tests for workflows

## 🚀 Creating a Skill

Detailed example of skill creation:

### 1. Create Structure
```
skills/email_writing/
├── SKILL.md
└── examples.md
```

### 2. Write SKILL.md
```markdown
# Email Writing Skill

## Description
Helps compose professional emails with tone adaptation.

## When to Use
- User asks to write email
- User wants email reviewed
- User needs email template

## Tools Required
- Gmail (for sending)
- Psychology engine (for tone)

## Step by Step
1. Understand email purpose and recipient
2. Consider user's communication style
3. Draft with appropriate formality
4. Adapt based on user's psychological profile
5. Allow editing before sending

## Memory Access
- Read: identity.md (communication preferences)
- Read: psychology.md (current emotional state)
- Write: episodic/[month].md (action logged)

## Examples

### Example 1: Formal Email
**Input**: Write professional email to CEO
**Process**: High formality, clear structure, professional tone
**Output**: [Email content]

### Example 2: Casual Follow-up
**Input**: Follow up with friend about meeting
**Process**: Lower formality, warm tone, conversational
**Output**: [Email content]

## Success Criteria
- Email appropriate for recipient
- Matches user's voice
- Clear and effective
- User satisfied with result

## Constraints
- No spam
- Respect privacy
- Double-check before sending
- User must approve before send
```

### 3. Test the Skill
```bash
# Test in interactive mode
python aria.py

# Type: "Create an email to my boss saying I need a day off"
# ARIA will use your email writing skill
```

### 4. Submit PR
- Include skill folder
- Add tests in `tests/test_skills.py`
- Document in PR description

## 📊 Code Review Checklist

When reviewing code:
- [ ] Does it follow PEP 8?
- [ ] Are there docstrings?
- [ ] Are there tests?
- [ ] Is it well-commented?
- [ ] Does it handle errors?
- [ ] Is it cross-platform?
- [ ] Does it respect user privacy?
- [ ] Does it follow ARIA's values?

## 🐛 Reporting Security Issues

**Do not open public issues for security vulnerabilities.**

Email: security@aria-os.com with:
- Description of vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if you have one)

## 💡 Questions?

- Check existing issues and discussions
- Read documentation
- Ask in GitHub Discussions
- Join our Discord community

## 🙏 Recognition

All contributors are recognized in:
- README.md contributors section
- CHANGELOG
- GitHub contributor graph

Thank you for helping make ARIA better! 🌟
