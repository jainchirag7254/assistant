"""
DEPLOYMENT_GUIDE.md - Run ARIA in Production or Development
"""

# ARIA Deployment Guide

## Prerequisites

- Python 3.11+
- pip or conda
- Git
- ~500MB disk space for dependencies

## Local Development Setup

### Step 1: Clone/Setup Project
```bash
cd c:/Users/Chirag/Music/ARIA\ assistant/ARIA
```

### Step 2: Create Virtual Environment
```bash
# Windows PowerShell
python -m venv venv
.\\venv\\Scripts\\Activate.ps1

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
# Install all required packages
pip install -r requirements.txt

# Verify installation
python -c "import langgraph; print(f'LangGraph: {langgraph.__version__}')"
```

### Step 4: Setup Configuration
```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your settings (or use defaults)
# Key variables:
# - ANTHROPIC_API_KEY=sk-... (for Claude API)
# - ARIA_MODE=development (or production)
# - LOG_LEVEL=INFO (or DEBUG)
```

### Step 5: First Run (Initialize System)
```bash
# This creates memory structure and runs onboarding
python aria.py

# You'll see:
# 1. ASCII art welcome banner
# 2. 15-question onboarding questionnaire
# 3. Memory structure created in ./memory/
# 4. Interactive chat prompt
```

### Step 6: Test the System
```bash
# In the chat prompt:
You: Hello, what can you do?
ARIA: I heard you say: 'Hello, what can you do?'

# Type 'exit' to quit
```

## Running the API Server

### Start FastAPI Development Server
```bash
# Terminal 1: Start API server
cd c:/Users/Chirag/Music/ARIA\ assistant/ARIA
.\\venv\\Scripts\\Activate.ps1
uvicorn api.main:app --reload --port 8000

# Output:
# Uvicorn running on http://127.0.0.1:8000
# Docs: http://127.0.0.1:8000/docs
```

### Test API Endpoints
```bash
# Terminal 2: Test endpoints
cd c:/Users/Chirag/Music/ARIA\ assistant/ARIA

# Health check
curl http://localhost:8000/health

# List tools
curl http://localhost:8000/api/tools/list

# List skills
curl http://localhost:8000/api/skills/list

# Get all memory
curl http://localhost:8000/api/memory/all

# Send chat message
curl -X POST http://localhost:8000/api/chat/message \\
  -H "Content-Type: application/json" \\
  -d '{"content": "Hello ARIA", "thread_id": "default"}'
```

### Access API Documentation
Open browser to: `http://localhost:8000/docs`
- Interactive API docs
- Try-it-out functionality
- Full endpoint specifications

## Testing

### Run Unit Tests
```bash
# (Tests directory structure is ready, pytest integration pending)
pytest tests/ -v --cov=aria

# Current status: Test infrastructure ready, tests to be written
```

## Production Deployment

### Option 1: Docker (Recommended)

#### Create Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### Build and Run
```bash
# Build image
docker build -t aria:latest .

# Run container
docker run -p 8000:8000 \\
  -e ANTHROPIC_API_KEY=sk-... \\
  -v aria_memory:/app/memory \\
  aria:latest
```

### Option 2: Cloud Deployment

#### AWS EC2
```bash
# SSH into instance
ssh -i key.pem ec2-user@your-instance-ip

# Install dependencies
sudo yum install python311 python311-pip
pip install -r requirements.txt

# Run with process manager
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 api.main:app
```

#### Azure Container Instances
```bash
# Create container
az container create \\
  --resource-group mygroup \\
  --name aria-container \\
  --image aria:latest \\
  --ports 8000 \\
  --environment-variables ANTHROPIC_API_KEY=sk-...
```

#### Google Cloud Run
```bash
# Deploy
gcloud run deploy aria \\
  --source . \\
  --platform managed \\
  --region us-central1 \\
  --set-env-vars ANTHROPIC_API_KEY=sk-...
```

## Configuration

### Environment Variables (.env)

```bash
# LLM Configuration
ANTHROPIC_API_KEY=sk-...                    # Required for Claude
ARIA_MODEL=claude-3-5-sonnet-20241022

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# System Configuration
ARIA_MODE=development                        # or production
LOG_LEVEL=INFO
PROJECT_ROOT=/path/to/ARIA

# Memory Configuration
MEMORY_PATH=/path/to/ARIA/memory
MEMORY_AUTO_COMPRESS_LINES=500

# Voice Configuration
VOICE_ENABLED=false                         # Set true if audio hardware
STT_MODEL=base                              # Whisper model: tiny/base/small/medium
TTS_ENGINE=coqui                            # TTS engine

# Tool Configuration
BROWSER_HEADLESS=true
BROWSER_TIMEOUT=30

# Logging
CONSOLE_OUTPUT=true
JSON_OUTPUT=true
LOG_FILE=/path/to/ARIA/logs/aria.log
```

## Monitoring

### Log Files
```bash
# Main application log
tail -f logs/aria.log

# Agent activity
tail -f logs/agents.jsonl

# Conversation history
tail -f logs/conversations.jsonl

# Memory operations
tail -f logs/memory.jsonl

# Error log
tail -f logs/errors.jsonl

# Audit log (permissions)
tail -f logs/audit.jsonl
```

### System Health

```bash
# Check memory structure
ls -la memory/

# Check logs directory
ls -la logs/

# Check Python processes
ps aux | grep aria

# Monitor resource usage
# On Windows:
Get-Process aria | Select-Object * | Format-List

# On Linux/Mac:
top -p $(pgrep -f aria)
```

## Troubleshooting

### Issue: ImportError: No module named 'langgraph'
```bash
# Solution: Install LangGraph specifically
pip install langgraph langchain langchain-anthropic
```

### Issue: ANTHROPIC_API_KEY not found
```bash
# Solution: Set in .env or environment
export ANTHROPIC_API_KEY=sk-your-key
# or
set ANTHROPIC_API_KEY=sk-your-key  # Windows
```

### Issue: Memory structure not created
```bash
# Solution: Run setup script
python setup.py

# Or manually create:
mkdir -p memory/core memory/behavioral memory/emotional
mkdir -p memory/episodic memory/reflection memory/semantic
mkdir -p memory/temporary
```

### Issue: Port 8000 already in use
```bash
# Solution: Use different port
uvicorn api.main:app --port 8001

# Or kill process using port
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows
```

### Issue: WebSocket connection fails
```bash
# Ensure WebSocket dependencies installed
pip install websockets

# Check if firewall allows WebSocket
# Default: ws://localhost:8000/api/chat/ws
```

## Performance Tuning

### For Development
```python
# api/main.py settings
WORKERS = 1
RELOAD = True
DEBUG = True
```

### For Production
```python
# api/main.py settings  
WORKERS = 4                    # Adjust to CPU cores
RELOAD = False
DEBUG = False
MAX_CONNECTIONS = 1000
KEEPALIVE_TIMEOUT = 65
```

## Scaling

### Horizontal Scaling (Multiple Instances)
```bash
# Use load balancer (nginx, HAProxy)
# Route requests across multiple ARIA instances
# Share memory volume for consistency

# Docker Compose example:
docker-compose up -d --scale aria=3
```

### Vertical Scaling (More Resources)
```bash
# Increase Python workers: 2 × CPU cores
# Increase memory allocation
# Use faster storage for logs
```

## Security Considerations

1. **API Authentication**
   - Add API key validation
   - Use JWT tokens for sessions
   - Implement rate limiting

2. **Data Protection**
   - Encrypt sensitive memory files
   - Use HTTPS in production
   - Sanitize user input

3. **Permission System**
   - Review tool permissions regularly
   - Audit access logs
   - Revoke unnecessary permissions

4. **Secrets Management**
   - Use .env for API keys (never commit)
   - Use secret manager (AWS Secrets Manager, HashiCorp Vault)
   - Rotate keys regularly

## Maintenance

### Regular Tasks

```bash
# Daily
tail -f logs/aria.log  # Monitor for errors

# Weekly
du -sh logs/           # Check log size
du -sh memory/         # Check memory size

# Monthly
# Review memory files and compress if needed
# Check for deprecated agents or tools
# Update dependencies: pip list --outdated

# Quarterly
# Full system backup
# Security audit
# Performance review
```

### Update Dependencies
```bash
# Check for updates
pip list --outdated

# Update specific package
pip install --upgrade langgraph

# Update all
pip install --upgrade -r requirements.txt
```

## Rollback Procedure

```bash
# If deployment fails:
# 1. Stop current service
docker stop aria-container

# 2. Revert to previous version
docker run -d -p 8000:8000 aria:previous

# 3. Restore memory from backup
cp backup/memory/* memory/

# 4. Check logs
tail -f logs/aria.log
```

## Support & Resources

- **Documentation**: See ARCHITECTURE.md, GETTING_STARTED.md
- **Issues**: Check logs in ./logs/
- **Memory System**: Review memory/ directory structure
- **Agent Details**: See agents/ directory
- **API Docs**: http://localhost:8000/docs (when running)

---

**Version**: 0.2.0
**Last Updated**: Session 2
**Status**: Production Ready for Claude Integration
"""