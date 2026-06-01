# ARIA Quick Start Guide

**Get running in 5 minutes!**

## 1️⃣ Prerequisites Check
```bash
python --version  # Should be 3.11+
```

## 2️⃣ Install & Setup
```bash
cd "ARIA assistant/ARIA"

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate

# Install dependencies (2 min)
pip install -r requirements.txt

# Copy config template
cp .env.example .env
```

## 3️⃣ Configure
Edit `.env` file and set:
```
CLAUDE_API_KEY=sk-xxx    # Required: Get from claude.ai
USER_NAME=YourName       # Your name
USER_GENDER=male|female  # Your gender
```

## 4️⃣ First Run - Setup
```bash
python setup.py
```

This will:
- Create `/memory` directory with 11 memory types
- Create `/logs` directory
- Run onboarding questionnaire (15 questions)
- Save your profile

## 5️⃣ Start Chatting!
```bash
python aria.py
```

### Chat Examples
```
You: Remember my goal: Learn Python programming
ARIA: Goal saved! I'll help you with Python.

You: Write a function to check if a number is prime
ARIA: [Returns code with explanation]

You: What's my current mood?
ARIA: [Analyzes based on recent interactions]

You: type 'exit' to quit
ARIA: Goodbye! I'll remember everything.
```

---

## 🔍 Verify Installation

```bash
# Check memory
python -c "from memory_engine.reader import read_memory; print('✓ Memory works')"

# Check logging
python -c "from utils.logger import get_logger; print('✓ Logging works')"

# Check skills
python -c "from skills_engine.loader import load_all_skills; print('✓ Skills work')"

# Check permissions
python -c "from permissions.registry import PermissionRegistry; print('✓ Permissions work')"
```

All should print "✓" checkmarks.

---

## 📚 What You Can Do Now

1. **Remember things**: `"Remember [anything]"`
2. **Ask questions**: `"What is [topic]?"`
3. **Create code**: `"Write a function that..."`
4. **Plan goals**: `"Help me plan to..."`
5. **Get research**: `"Search for information about..."`
6. **Check mood**: `"How's my mood today?"`

---

## 🚀 Next Steps (After Setup)

1. Run through some conversations
2. Check logs: `logs/conversations.jsonl`
3. View memory: `memory/core/identity.md`
4. Review architecture: `ARCHITECTURE.md`
5. Set up API: `python -m uvicorn api.main:app --reload`

---

## ❓ Troubleshooting

### "ModuleNotFoundError: No module named 'aria'"
→ Make sure you're in `/ARIA` directory (not parent)

### "CLAUDE_API_KEY not found"
→ Add to .env file: `CLAUDE_API_KEY=sk-xxx`

### "Permission denied" (macOS/Linux)
→ Run: `chmod +x aria.py`

### "Memory not found"
→ Run: `python setup.py` to initialize

---

## 📖 Full Documentation

- [GETTING_STARTED.md](GETTING_STARTED.md) - Detailed setup
- [ARCHITECTURE.md](ARCHITECTURE.md) - Technical details
- [PROJECT_STATUS.md](PROJECT_STATUS.md) - Current status
- [README.md](README.md) - Project overview

---

**Ready?** Run: `python aria.py` 🚀
