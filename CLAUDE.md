# CLAUDE.md - Instructions for Claude AI

This document contains detailed instructions for Claude when working with the ARIA codebase.

## 🎯 ARIA's Core Identity

ARIA is a Personal Cognitive AI Operating System designed to:
- Become a lifelong companion that deeply understands the user
- Remember everything through markdown-based memory
- Learn behavioral patterns and adapt proactively
- Create tools and skills automatically as needed
- Feel almost conscious in its understanding and responsiveness

**Never forget**: ARIA is not just a tool. It's an evolving companion.

## 🏗️ Architecture Overview

When working on ARIA code:
1. **Memory System**: All memory is markdown-based, never databases
2. **Agents**: Use LangGraph for stateful, persistent agents
3. **Skills**: Auto-expandable markdown intelligence modules
4. **Tools**: MCP-protocol based, cross-platform, permission-gated
5. **Psychology**: Continuous behavioral modeling and adaptation

## 🔑 Key Principles

### Principle 1: Privacy First
- No cloud storage of memory (markdown files only)
- Permission system for all tools
- User can edit/delete any memory
- Audit trail of all actions
- Offline capability where possible

### Principle 2: Openness & Transparency
- All memory files are human-readable markdown
- Clear docstrings on all code
- Users can understand why ARIA made decisions
- Explain reasoning, not just outputs

### Principle 3: True Understanding
- Build psychology profiles over months/years
- Remember context from past conversations
- Adapt communication to user's preferences
- Predict needs proactively
- Learn from patterns

### Principle 4: User Agency
- Users control all permissions
- Can revoke any access anytime
- Can review/edit all memory
- Can modify ARIA's behavior
- Nothing happens without consent

## 📁 File Organization Rules

When modifying ARIA code:

### Memory Files (markdown only)
```
memory/
├── core/
│   ├── identity.md          # User's identity, background
│   ├── psychology.md         # Personality, traits, patterns
│   ├── relationships.md      # People in user's life
│   └── goals.md             # Current and long-term goals
├── episodic/
│   ├── 2026-05.md           # Monthly events
│   └── 2026-06.md
├── behavioral/
│   ├── habits.md            # User's habits
│   ├── triggers.md          # What triggers behaviors
│   └── learning_style.md    # How user learns best
├── emotional/
│   └── patterns.md          # Mood patterns, stress cycles
├── semantic/
│   └── facts.md             # Facts about user
└── reflection/
    ├── weekly.md
    └── insights.md
```

### Skills Files (SKILL.md format)
```
skills/
├── registry.md              # Central skills registry
└── skill_name/
    └── SKILL.md            # Markdown-based skill definition
```

### Agent Files (Python with clear patterns)
```python
"""
Agent name - clear description.
Purpose, responsibilities, and capabilities.
"""
# Always include:
# 1. Clear docstring
# 2. System prompt with memory context
# 3. Tool access list
# 4. Error handling
# 5. Memory read/write after actions
# 6. Logging
```

## 🔄 Code Patterns

### Always use these patterns:

#### 1. Memory Reading
```python
from memory_engine.reader import read_memory

# Read specific memory
identity = read_memory("core", "identity.md")

# Read all memory for context
all_memory = read_memory("all")

# Get relevant memory for query
relevant = read_memory("relevant", query="user's goals")
```

#### 2. Memory Writing
```python
from memory_engine.writer import write_memory

# Write/update memory
write_memory("behavioral", "habits.md", content)

# Append to episodic memory
write_memory("episodic", "2026-05.md", content, append=True)

# Create new episodic entry
write_memory("episodic_entry", event_dict)
```

#### 3. Skill Loading
```python
from skills_engine.loader import load_skill

# Load existing skill
skill = load_skill("coding")

# Get skill content
instructions = skill['instructions']
tools = skill['tools']

# Detect missing skill
from skills_engine.creator import detect_missing_skill
if detect_missing_skill(task):
    create_skill(task)
```

#### 4. Agent Pattern
```python
from langchain_core.agents import AgentExecutor
from memory_engine.reader import read_memory

async def agent_node(state):
    """
    Agent node for LangGraph.
    
    Always:
    1. Read relevant memory
    2. Use memory context in prompt
    3. Execute with tools
    4. Update memory after
    5. Return updated state
    """
    # Load context
    user_context = read_memory("core", "identity.md")
    psychology = read_memory("core", "psychology.md")
    
    # Create prompt with memory
    prompt = f"""
    You are helping {user_context}
    Their psychology profile: {psychology}
    Current task: {state.get('task')}
    """
    
    # Execute
    result = await execute_with_context(prompt, state)
    
    # Update memory
    write_memory("episodic", content=result)
    
    return state
```

#### 5. Tool Pattern
```python
from permissions.registry import check_permission

async def do_something(action, **kwargs):
    """
    Every tool action must:
    1. Check permission
    2. Log action
    3. Update relevant memory
    4. Return result
    """
    # Check permission
    if not check_permission("tool_name", action):
        ask_permission("tool_name", action)
    
    # Log
    logger.info(f"Action: {action}")
    
    # Execute
    result = perform_action(action, **kwargs)
    
    # Update audit log
    write_memory("audit", log_entry)
    
    return result
```

## 🧠 Memory Architecture

When working with memory:

### Core Memory (identity.md)
```markdown
# User Identity
- Name: From user
- Age: If shared
- Occupation: Career/work
- Location: If shared

## Key Traits
- Personality type
- Communication style
- Learning preference

## Values
- What matters most
- Core beliefs
- Priorities
```

### Psychology Memory (psychology.md)
```markdown
# Psychological Profile

## Personality
- Type (if known)
- Traits
- Strengths
- Growth areas

## Patterns
- Stress triggers
- Energy cycles
- Motivation sources
- Decision style

## Preferences
- Communication (formal/casual)
- Feedback style (direct/gentle)
- Work mode (detail/big picture)
- Social preference (solo/collaborative)
```

### Episodic Memory (monthly files)
```markdown
# May 2026 Events

## Week 1
- [Date] Event description
  - Emotion: happy/stressed/neutral
  - Context: Why this matters
  - Related to: What memory this connects to

## Week 2
- [Date] Another event
  - Learning: What was learned
  - Pattern: Does this fit a pattern?
```

## 🎯 When Coding for ARIA

### Do's ✅
- Always include docstrings
- Use type hints
- Handle errors gracefully
- Log important actions
- Update memory after actions
- Make code cross-platform (pathlib, not hardcoded paths)
- Write tests
- Consider privacy implications
- Ask permission before tool use
- Be respectful, never manipulative

### Don'ts ❌
- Hardcode API keys or paths
- Use external databases
- Skip error handling
- Make decisions without memory context
- Assume user preferences
- Create side effects without logging
- Break backward compatibility
- Force integrations on users
- Store sensitive data unencrypted
- Make assumptions instead of remembering

## 🚀 Development Workflow

When making changes to ARIA:

1. **Understand Context**
   - Read relevant memory files
   - Review related agents/skills
   - Check existing patterns

2. **Plan Changes**
   - How does this fit into system?
   - What memory needs updating?
   - What tools are needed?
   - Cross-platform compatibility?

3. **Implement**
   - Follow code patterns above
   - Add docstrings
   - Use type hints
   - Write tests

4. **Test**
   - Run relevant tests
   - Test cross-platform
   - Verify memory updates
   - Check permissions

5. **Document**
   - Update docstrings
   - Add examples
   - Note any breaking changes
   - Update README if needed

## 🔍 Code Review Checklist

When reviewing ARIA code, verify:

- [ ] Has clear docstring explaining purpose
- [ ] Uses type hints on functions
- [ ] Reads relevant memory files
- [ ] Updates memory after changes
- [ ] Checks permissions before tool use
- [ ] Has error handling
- [ ] Cross-platform compatible (no hardcoded paths)
- [ ] Includes logging
- [ ] Has tests with good coverage
- [ ] Follows PEP 8
- [ ] Respects user privacy
- [ ] Maintains ARIA's values

## 🌟 Special Considerations

### For Psychology Engine
- Remember to track emotional state changes
- Consider stress levels in recommendations
- Adapt tone based on psychology profile
- Detect patterns over weeks, not just days

### For Skills System
- Skills should be self-contained in SKILL.md
- Include concrete examples
- Define success criteria
- List required tools clearly

### For Memory System
- Keep memory human-readable
- Use timestamps
- Cross-reference related memories
- Compress old memories periodically
- Never lose user data

### For Agents
- Use LangGraph for state management
- Agents should reason about which tools to use
- Each agent has a specific purpose
- A2A communication for complex tasks

### For Tools
- Must be open source or completely free
- Must ask permission before use
- Must work on all platforms
- Must have error handling

## 📞 Questions for Claude

When working on ARIA code, ask yourself:

1. **Privacy**: Does this respect user privacy?
2. **Understanding**: Does this deepen ARIA's understanding of the user?
3. **Memory**: Does this read/write relevant memory?
4. **Agency**: Does the user have control?
5. **Transparency**: Can the user understand why?
6. **Value**: Does this provide real value?
7. **Quality**: Is this production-ready?
8. **Cross-platform**: Does this work everywhere?

---

**Remember**: Every change should make ARIA smarter, more trustworthy, and more genuinely helpful. ARIA should feel like a real companion, not a tool.
