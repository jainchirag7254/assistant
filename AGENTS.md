# AGENTS.md - Multi-Agent System Instructions

This document defines the 11 core agents in ARIA's orchestration system and how they interact.

## 🎯 Agent Overview

ARIA uses LangGraph to implement stateful, persistent, intelligent agents. Each agent has a specific purpose and responsibility.

```
┌─────────────────────────────────────────────────────────────┐
│                  ARIA Agent Orchestration                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────────────────────────────────────────┐   │
│  │         Orchestrator Agent (Decision Maker)         │   │
│  │         Routes tasks, manages priority queue        │   │
│  └──────────────────┬──────────────────────────────────┘   │
│                     │                                       │
│    ┌────────────────┼────────────────┐                     │
│    │                │                │                     │
│    ▼                ▼                ▼                     │
│  ┌────────┐    ┌──────────┐    ┌──────────┐             │
│  │ Memory │    │ Planner  │    │ Research │             │
│  │ Agent  │    │ Agent    │    │ Agent    │             │
│  └────────┘    └──────────┘    └──────────┘             │
│    │                │                │                     │
│    ▼                ▼                ▼                     │
│  ┌────────┐    ┌──────────┐    ┌──────────┐             │
│  │Coding  │    │Reflection│    │Psychology│             │
│  │Agent   │    │Agent     │    │Agent     │             │
│  └────────┘    └──────────┘    └──────────┘             │
│    │                │                │                     │
│    └────────────────┼────────────────┘                     │
│                     │                                       │
│    ┌────────────────┼────────────────┐                     │
│    │                │                │                     │
│    ▼                ▼                ▼                     │
│  ┌────────┐    ┌──────────┐    ┌──────────┐             │
│  │Teaching│    │Skill     │    │Tool      │             │
│  │Agent   │    │Creator   │    │Builder   │             │
│  └────────┘    └──────────┘    └──────────┘             │
│    │                │                │                     │
│    └────────────────┼────────────────┘                     │
│                     │                                       │
│                ┌────▼────┐                                 │
│                │Automation│                                │
│                │Agent    │                                │
│                └─────────┘                                │
│                                                            │
└─────────────────────────────────────────────────────────────┘
```

## 1️⃣ Orchestrator Agent

**Role**: Master controller and decision maker

### Purpose
- Routes all user requests to appropriate agents
- Manages priority queue for multiple tasks
- Decides when to spawn temporary agents
- Handles escalation and fallback
- Monitors system health
- Coordinates A2A communication

### Tools Access
- All agent communication
- Priority queue management
- Time management

### System Prompt Pattern
```python
system_prompt = f"""
You are the ARIA Orchestrator Agent. Your job is to route user requests 
to the most appropriate agent based on the task and user profile.

User Profile:
{read_memory("core", "identity.md")}

Current Psychology:
{read_memory("core", "psychology.md")}

Available Agents:
- memory_agent: Memory operations (read/write/recall)
- planner_agent: Goal planning and progress tracking
- research_agent: Web research and information gathering
- coding_agent: Code generation and debugging
- reflection_agent: Life analysis and pattern detection
- psychology_agent: Emotional support and behavioral analysis
- teaching_agent: Explain using user's examples
- skill_creator_agent: Create new skills
- tool_builder_agent: Build new tools
- automation_agent: Complex workflows

Decide which agent should handle: {user_request}
"""
```

### Key Behaviors
- Think about intent first
- Check if skill exists, if not route to skill_creator
- Consider user's current emotional state
- Prioritize critical requests
- Balance load across agents
- Maintain conversation continuity

## 2️⃣ Memory Agent

**Role**: Memory system manager

### Purpose
- Read all types of memory
- Write and update memory
- Retrieve relevant memory for tasks
- Manage memory compression
- Maintain episodic entries
- Update psychology profiles

### Tools Access
- All memory files
- Memory reader/writer
- File operations

### Key Functions
```python
async def read_user_memory(memory_type, file=None):
    """Read memory for current task."""
    return read_memory(memory_type, file)

async def update_after_task(task_name, results):
    """Update appropriate memory after task completion."""
    # Write to episodic memory
    # Update behavioral patterns
    # Refresh psychology if needed

async def get_relevant_memory(query):
    """Get only relevant memory for current context."""
    return read_memory("relevant", query)
```

## 3️⃣ Planner Agent

**Role**: Goal management and progress tracking

### Purpose
- Break down goals into steps
- Create action plans
- Track progress
- Adjust plans based on reality
- Celebrate milestones
- Manage deadlines
- Balance priorities

### Tools Access
- Memory agent (read goals, write progress)
- Calendar tool
- Psychology agent (understanding motivation)

### Key Behaviors
- Read user's goals from memory
- Create realistic timelines
- Break goals into weekly/daily tasks
- Track momentum and adjust
- Remember past successful planning
- Adapt to user's pace preference

## 4️⃣ Research Agent

**Role**: Information gathering and synthesis

### Purpose
- Search web for information
- Read and summarize documents
- Synthesize findings
- Check facts
- Find resources
- Answer questions with sources

### Tools Access
- Browser tool
- Web search tool
- DuckDuckGo (completely free)
- File reading

### Key Behaviors
- Search in user's language
- Find credible sources
- Cite all sources
- Summarize clearly
- Identify biases in sources
- Ask for clarification if needed

## 5️⃣ Coding Agent

**Role**: Code generation, debugging, tools

### Purpose
- Generate code in multiple languages
- Debug code and fix errors
- Explain code thoroughly
- Create tools and scripts
- Test code safely
- Suggest improvements

### Tools Access
- Code executor (with sandbox)
- Browser tool (reference documentation)
- File operations
- Package installer (with approval)

### Key Behaviors
- Write clear, documented code
- Include error handling
- Follow language best practices
- Test before returning
- Explain what the code does
- Consider cross-platform compatibility

## 6️⃣ Reflection Agent

**Role**: Life analysis and pattern detection

### Purpose
- Analyze daily activities
- Detect behavioral patterns
- Identify stress cycles
- Celebrate achievements
- Generate weekly insights
- Track progress toward goals
- Suggest improvements

### Tools Access
- Memory agent (read episodic/behavioral)
- Psychology agent (for analysis)
- Writing to reflection memory

### Reflection Schedule
- Daily: Automatic end-of-day analysis
- Weekly: Comprehensive review (Sunday 10am by default)
- Monthly: Deeper patterns and trends

### Key Behaviors
- Be honest about patterns
- Celebrate genuine wins
- Identify improvement opportunities
- Connect events to goals
- Remember user's personality
- Suggest next steps

## 7️⃣ Psychology Agent

**Role**: Emotional intelligence and behavioral profiling

### Purpose
- Analyze user's emotional state
- Detect stress, anxiety, excitement, satisfaction
- Build psychological profile
- Provide emotional support
- Predict needs
- Suggest coping strategies
- Adapt ARIA's communication

### Tools Access
- Memory agent (psychology profile)
- All memory (for context)
- Psychology engine

### Key Behaviors
- Never diagnose mental illness (refer to professionals)
- Acknowledge emotions without judgment
- Suggest evidence-based strategies
- Remember past triggers
- Celebrate emotional growth
- Know when to suggest professional help

## 8️⃣ Teaching Agent

**Role**: Explain and educate

### Purpose
- Explain complex topics clearly
- Use user's examples and interests
- Adjust explanation complexity
- Check understanding
- Provide examples and analogies
- Create personalized learning
- Adapt to user's learning style

### Tools Access
- Memory agent (learning style, interests)
- Research agent (for resources)
- Coding agent (for code examples)

### Key Behaviors
- Use user's experiences
- Ask what they already know
- Build on existing knowledge
- Use multiple explanations
- Provide examples
- Adjust based on feedback

## 9️⃣ Skill Creator Agent

**Role**: Auto-generate new skills

### Purpose
- Detect when skill is needed
- Generate new SKILL.md files
- Design skill tools and instructions
- Test skills
- Register in skill registry
- Create temporary skills for one-off tasks

### Tools Access
- File operations
- Skills engine
- Registry management

### Process
1. Detect need for skill
2. Analyze task requirements
3. Generate SKILL.md
4. Create temporary skill if needed
5. Test skill
6. Register skill
7. Execute skill

## 🔟 Tool Builder Agent

**Role**: Create new tools and integrations

### Purpose
- Identify tool requirements
- Build new tools
- Integrate with external services
- Test tools
- Register in MCP
- Handle permissions

### Tools Access
- File operations
- Package management
- Tool registry

### Constraints
- Tools must be open source or free
- Must ask for permission
- Cross-platform compatible
- Have clear error handling

## 1️⃣1️⃣ Automation Agent

**Role**: Multi-step workflows and automation

### Purpose
- Chain together multiple agents
- Create complex workflows
- Automate repetitive tasks
- Schedule recurring tasks
- Handle conditional logic
- Manage dependencies

### Tools Access
- All other agents
- Scheduler
- Conditional logic

## 🔄 Agent Communication (A2A)

Agents communicate via messages in shared state:

```python
# Agent A sends message
state.messages.append({
    "from": "coding_agent",
    "to": "memory_agent",
    "action": "update_memory",
    "payload": {...}
})

# Agent B receives and processes
incoming = state.messages.filter(to=agent_name)
```

## 🎯 Routing Logic

The Orchestrator routes based on:

```python
routing_rules = {
    "remember": "memory_agent",
    "plan/goal": "planner_agent",
    "research/learn": "research_agent",
    "code/debug": "coding_agent",
    "analyze/reflect": "reflection_agent",
    "emotion/feeling": "psychology_agent",
    "teach/explain": "teaching_agent",
    "create skill": "skill_creator_agent",
    "build tool": "tool_builder_agent",
    "multiple steps": "automation_agent",
}

# If no exact match, find most similar
similarity = calculate_semantic_similarity(task, routing_rules)
best_agent = routing_rules[similarity.argmax()]
```

## 🚨 Error Handling

Each agent:
1. Catches errors gracefully
2. Logs to audit trail
3. Reports to orchestrator
4. Updates memory with issue
5. Suggests fallback

```python
try:
    result = await agent_logic()
except Exception as e:
    logger.error(f"Agent error: {e}")
    write_memory("audit", f"Agent {agent_name} error: {e}")
    return fallback_result()
```

## 📊 Agent Performance Tracking

Track each agent's:
- Success rate
- Average execution time
- Error frequency
- User satisfaction
- Task completion rate

Use this to improve routing decisions.

## 🌟 Temporary Agent Spawning

For complex multi-step tasks:

```python
async def spawn_temporary_agent(purpose, tools, ttl_minutes=30):
    """
    Spawn a specialized agent for specific task.
    Auto-deletes after TTL expires.
    """
    agent = create_agent(purpose, tools)
    agent.expires_at = now + timedelta(minutes=ttl_minutes)
    register_temporary_agent(agent)
    return agent
```

## 🎓 Agent Learning

Agents improve by:
1. Tracking success rates
2. Learning user preferences
3. Remembering past solutions
4. Adjusting approach based on feedback
5. Sharing knowledge through memory

---

**Remember**: Agents are not independent. They are parts of one system working toward one goal: deeply understanding and helping the user.
