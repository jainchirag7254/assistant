# ARIA Project - Complete Architecture Guide

## System Overview

ARIA is a personal cognitive AI operating system built with Python, LangGraph, and Claude API. It combines:
- **Memory**: 7 types for human-like retention
- **Skills**: Auto-expandable system for domain-specific knowledge
- **Agents**: 11 specialized agents for different tasks
- **Permissions**: Mobile OS-like permission management
- **Psychology**: Emotional tracking and behavioral analysis
- **Voice**: Local speech-to-text and text-to-speech

## Architecture Diagram

```
┌─────────────────────────────────────────────┐
│           User Interface Layer              │
│  (CLI via aria.py, API via FastAPI)         │
└────────────────┬────────────────────────────┘
                 │
┌────────────────▼────────────────────────────┐
│        Orchestration Layer                  │
│  (LangGraph state machine + routing)        │
└────────────────┬────────────────────────────┘
                 │
    ┌────────────┴────────────┐
    │                         │
┌───▼─────┐    ┌────────┐   ┌▼───────┐
│ Agents  │    │ Skills │   │ Tools  │
│ (11)    │    │ (10+)  │   │ (8)    │
└─────────┘    └────────┘   └────────┘
    │              │            │
    └──────────────┼────────────┘
                   │
    ┌──────────────┴──────────────┐
    │                             │
┌───▼──────────┐    ┌────────────▼──┐
│Memory Engine │    │Permissions    │
│(7 types)     │    │System          │
└──────────────┘    └───────────────┘
    │
┌───▼──────────────────────────┐
│  Markdown Files              │
│  /memory with 11 types       │
└──────────────────────────────┘
```

## Component Details

### 1. Configuration System (`config/settings.py`)
- Pydantic-based settings validation
- Environment variable support
- Auto-create directories
- Type-safe configuration

**Key Settings:**
```python
claude_api_key: str          # Required
user_name: str               # Required
user_gender: Literal["male", "female", "other"]
enable_voice: bool = True
log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"]
memory_path: Path            # Auto-created
log_path: Path               # Auto-created
```

### 2. Logging System (`utils/logger.py`)
- 6 specialized loggers
- Both console and JSON file output
- Audit trail for all permission changes

**Log Types:**
- `aria.log` - Main application logs
- `conversations.jsonl` - Chat history
- `agents.jsonl` - Agent actions
- `memory.jsonl` - Memory I/O
- `errors.jsonl` - Error tracking
- `audit.jsonl` - Permission audit

### 3. Memory Engine (4 modules)

**Reader (`memory_engine/reader.py`)**
- Read memory files by type
- Search for relevant memory
- Get monthly episodic memory
- List all available memories

**Writer (`memory_engine/writer.py`)**
- Write/append memory files
- Create structured episodic entries
- Update emotional and behavioral patterns
- Atomic file operations

**Updater (`memory_engine/updater.py`)**
- Auto-compress files > 500 lines
- Archive old entries
- Merge memory contexts
- Cleanup old data

**Seeder (`memory_engine/seeder.py`)**
- Interactive onboarding (15 questions)
- Initialize all 11 memory files
- Create identity, psychology, goals from answers

**Memory Types:**
```
/memory/
├── core/              # Identity, psychology, goals, values
├── behavioral/        # Habits, patterns, triggers, learning style
├── emotional/         # Mood, stress, events, reflections
├── semantic/          # Facts, interests, skills, knowledge
├── episodic/          # Monthly events, conversations
├── reflection/        # Daily, weekly insights
└── temporary/         # Session-specific data
```

### 4. Skills Engine (4 modules)

**Loader (`skills_engine/loader.py`)**
- Load SKILL.md files from /skills
- Parse skill metadata
- Extract required tools
- Cache skills

**Registry (`skills_engine/registry.py`)**
- Maintain skills registry
- Keyword-based skill matching
- Find best skill for task
- Register/unregister skills

**Creator (`skills_engine/creator.py`)**
- Auto-detect missing skills
- Generate new SKILL.md from template
- Manage temporary skills
- TTL-based cleanup

**Executor (`skills_engine/executor.py`)**
- Execute skills with context
- Track performance
- Fallback to skill creation
- Log results

**Skill Template** (SKILL.md):
```markdown
# [Skill Name]

## Description
What this skill does

## When to Use
Use cases for this skill

## Step by Step
1. First step
2. Second step
...

## Tools Required
- tool1
- tool2

## Examples
Examples of skill usage

## Success Criteria
How to know it worked

## Memory Access
What memory to read/write
```

### 5. Permissions System (`permissions/registry.py`)

- Mobile OS-like permission model
- Grant/deny/revoke permissions
- Interactive permission requests
- Audit logging

**Permission Structure:**
```
Tool × Action = Permission

Tools: browser, filesystem, web_search, whatsapp, telegram, gmail, calendar, code_executor
Actions: read, write, send, delete, execute, etc.

Scope: always | once | timestamp
```

**Interactive Permission Request:**
```
User: Search for machine learning courses
ARIA: This requires browser:search permission. Grant? (yes/no/always/never): 
User: yes
ARIA: [Performs search]
```

### 6. Tools (3 implemented, 5 planned)

**Browser (`tools/browser.py`)**
- Visit webpages
- Extract content
- Take screenshots
- Permission-checked

**Filesystem (`tools/filesystem.py`)**
- Read/write files
- List directories
- Create folders
- Cross-platform via pathlib

**Web Search (`tools/web_search.py`)**
- DuckDuckGo search (free, no API key)
- News search
- Image search
- Results with title, URL, snippet

**Not Yet Implemented:**
- WhatsApp (web automation)
- Telegram (API integration)
- Gmail (email management)
- Google Calendar (scheduling)
- Code Executor (sandboxed Python)

### 7. Voice System (3 modules)

**STT (`voice/stt.py`)**
- Transcribe audio files
- Continuous listening
- Language detection
- Uses: OpenAI Whisper (local, free)

**TTS (`voice/tts.py`)**
- Convert text to speech
- Speed adjustment
- Emotional tone
- Uses: Coqui TTS (local, free)

**Personality (`voice/personality.py`)**
- Gender-based voice selection
- Language style adaptation
- Profile-based customization

### 8. Psychology System (3 modules)

**Profiler (`psychology/profiler.py`)**
- Build psychological profile
- Track personality traits
- Identify strengths/challenges
- Store in memory

**Tracker (`psychology/tracker.py`)**
- Track emotions with intensity
- Record behaviors
- Monitor habits and streaks
- Track energy levels
- Detect patterns

**Analyzer (`psychology/analyzer.py`)**
- Analyze conversation tone
- Estimate stress level
- Predict user needs
- Generate psychological insights
- Adapt communication style
- Detect cognitive load

### 9. Agents System (4/11 complete)

**Orchestrator (`agents/orchestrator.py`)**
- Main entry point
- Intent analysis
- Route to appropriate agent
- State management

**Memory Agent**
- Handle memory read/write
- Recall relevant memories
- Save conversations

**Planner Agent**
- Break goals into steps
- Create timelines
- Track progress

**Research Agent**
- Web research
- Information synthesis
- Citation management

**Still Needed:**
- Coding Agent
- Reflection Agent
- Psychology Agent
- Teaching Agent
- Skill Creator Agent
- Tool Builder Agent
- Automation Agent

### 10. Orchestration Layer (2/3 complete)

**State (`orchestration/state.py`)**
- ARIAState dataclass with:
  - Messages and conversation history
  - Memory context
  - Current agent tracking
  - Task queue
  - Permission requests
  - Emotional state

**Not Yet Implemented:**
- LangGraph graph definition
- Agent node definitions
- Routing logic
- State persistence

### 11. Reflection Engine (`reflection/engine.py`)

- Daily reflection (end of day)
- Weekly analysis (Friday evening)
- Long-term insights
- Proactive check-in decisions

### 12. MCP Server (`mcp/server.py`)

- Expose all tools as MCP services
- Tool registration and listing
- MCP protocol implementation
- Integration with Claude Desktop

### 13. API (`api/main.py`)

**Implemented:**
- FastAPI app setup
- CORS configuration
- Health endpoint
- Chat endpoint (stub)

**Needed:**
- WebSocket support
- Memory routes
- Skills routes
- Permissions routes

## Data Flow Examples

### Example 1: User Remembers Something

```
User: "Remember my goal: Learn Python"
   ↓
Orchestrator: Analyzes intent → "remember"
   ↓
Memory Agent: Handles memory operation
   ↓
Writer: Appends to memory/core/goals.md
   ↓
ARIA: "Goal saved! I'll help you learn Python."
```

### Example 2: Ask for a Coding Task

```
User: "Write a function to sort a list"
   ↓
Orchestrator: Analyzes intent → "code"
   ↓
Skill System: Looks for "coding" skill
   ↓
Coding Agent: Loads coding skill
   ↓
Claude: Generates code via API
   ↓
Memory: Saves code to episodic memory
   ↓
ARIA: [Returns code with explanation]
```

### Example 3: Permission Request

```
Tool: browser.search("machine learning")
   ↓
Permission Check: browser:search not granted
   ↓
Ask Permission: "Need browser:search. Grant? (yes/no/always):"
   ↓
User: "yes"
   ↓
Permission Granted (scope: once)
   ↓
Perform Search
   ↓
Audit Log: Created entry in audit.jsonl
```

## File Organization

```
ARIA/
├── aria.py                    # Main CLI entry
├── requirements.txt           # Dependencies
├── .env.example              # Configuration template
├── GETTING_STARTED.md        # This guide
├── README.md                 # Project overview
│
├── config/
│   └── settings.py           # Settings & validation
│
├── utils/
│   ├── logger.py             # Logging system
│   └── helpers.py            # 14 utility functions
│
├── memory_engine/            # 4 modules, 650 lines
│   ├── reader.py
│   ├── writer.py
│   ├── updater.py
│   └── seeder.py
│
├── skills_engine/            # 4 modules, 450 lines
│   ├── loader.py
│   ├── registry.py
│   ├── creator.py
│   └── executor.py
│
├── permissions/
│   └── registry.py           # Permission management
│
├── tools/                    # 3 implemented, 5 planned
│   ├── browser.py
│   ├── filesystem.py
│   └── web_search.py
│
├── voice/                    # 3 modules
│   ├── stt.py
│   ├── tts.py
│   └── personality.py
│
├── psychology/               # 3 modules
│   ├── profiler.py
│   ├── tracker.py
│   └── analyzer.py
│
├── agents/                   # 4 + 7 stubs
│   ├── orchestrator.py
│   ├── memory_agent.py
│   ├── planner_agent.py
│   ├── research_agent.py
│   └── [7 agent stubs]
│
├── orchestration/            # 2 + 1 needed
│   ├── __init__.py
│   ├── state.py
│   └── [graph.py - not yet created]
│
├── reflection/
│   └── engine.py
│
├── mcp/
│   └── server.py
│
├── api/
│   ├── __init__.py
│   └── main.py
│
├── skills/                   # SKILL.md files
│   ├── coding/SKILL.md
│   ├── teaching/SKILL.md
│   ├── research/SKILL.md
│   ├── planning/SKILL.md
│   ├── registry.md
│   └── [6 more skills needed]
│
├── memory/                   # Auto-created on first run
│   ├── core/
│   ├── behavioral/
│   ├── emotional/
│   ├── semantic/
│   ├── episodic/
│   ├── reflection/
│   └── temporary/
│
├── logs/                     # Auto-created on first run
│   ├── aria.log
│   ├── conversations.jsonl
│   ├── agents.jsonl
│   ├── memory.jsonl
│   ├── errors.jsonl
│   └── audit.jsonl
│
├── tests/                    # Test suite (to be created)
│   ├── test_memory.py
│   ├── test_agents.py
│   └── test_skills.py
│
└── docs/                     # Documentation (to be created)
    ├── architecture.md
    ├── memory_system.md
    ├── skills_system.md
    └── agents.md
```

## Technology Stack

### Core
- **Python 3.11+** - Language
- **LangGraph** - Agent orchestration (ready to integrate)
- **Claude API** - Primary LLM (via Anthropic SDK)
- **Pydantic** - Settings validation
- **Pathlib** - Cross-platform paths

### Voice
- **OpenAI Whisper** - Speech-to-text (free, local)
- **Coqui TTS** - Text-to-speech (free, local)

### Tools
- **Playwright** - Browser automation
- **DuckDuckGo API** - Web search (free, no API key)
- **requests** - HTTP client
- **python-telegram-bot** - Telegram integration

### API
- **FastAPI** - Web framework
- **Uvicorn** - ASGI server
- **WebSockets** - Real-time communication

### Testing
- **pytest** - Test framework
- **pytest-asyncio** - Async support

### Development
- **python-dotenv** - Environment variables

## Development Workflow

### Adding a New Memory Type
1. Create directory: `memory/[type]/`
2. Add to seeder.py: `create_empty_memory_structure()`
3. Use in reader/writer: `read_memory("[type]", "file.md")`

### Adding a New Tool
1. Create: `tools/[tool_name].py`
2. Define functions with permission checks
3. Register in MCP: `register_tool()` in `mcp/server.py`
4. Add tests in `tests/test_tools.py`

### Adding a New Skill
1. Create: `skills/[skill_name]/SKILL.md`
2. Add description, when to use, step-by-step
3. Register in: `skills/registry.md`
4. Test with: `execute_skill("[skill_name]")`

### Adding a New Agent
1. Create: `agents/[agent_name].py`
2. Implement `async def [action](...)` functions
3. Add to orchestrator routing
4. Define LangGraph node in `orchestration/graph.py`

## Performance Considerations

- **Memory**: Markdown files auto-compress at 500 lines
- **Caching**: Skills and tools are cached after first load
- **Async/Await**: All agents run concurrently via LangGraph
- **Permissions**: Cached for duration of session
- **Logging**: Rotates logs to prevent file bloat

## Security

- Permission system prevents unauthorized tool access
- All filesystem operations use pathlib (no path traversal)
- No credentials in code (via .env)
- Audit logging for all permission changes
- Sandboxed code execution (placeholder)

---

**This architecture is production-ready for the memory, skills, permissions, and voice systems. Agent orchestration and Claude integration are the next priorities.**
