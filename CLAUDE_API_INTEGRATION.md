"""
CLAUDE_API_INTEGRATION.md - Add Intelligence to ARIA
"""

# Claude API Integration Guide

## Overview

ARIA is structurally complete but needs Claude API integration to add intelligent response generation. This guide walks through adding Claude to each component.

## Prerequisites

1. **Anthropic Account**: Create at https://console.anthropic.com
2. **API Key**: Generate from settings
3. **Python SDK**: Already in requirements.txt (`anthropic==0.48.0`)

## Quick Setup

### 1. Get API Key

```bash
# Visit: https://console.anthropic.com/account/keys
# Create new API key
# Copy the key (starts with sk-)
```

### 2. Add to .env

```bash
# .env file
ANTHROPIC_API_KEY=sk-ant-v7-...your-key-here...

# Verify
echo $ANTHROPIC_API_KEY  # Should print your key
```

### 3. Test Connection

```python
from anthropic import Anthropic

client = Anthropic()
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=100,
    messages=[
        {"role": "user", "content": "Hello, Claude!"}
    ]
)
print(response.content[0].text)
```

## Integration Points

### 1. Orchestrator Agent (Primary)

**File**: `agents/orchestrator.py`

**Current**:
```python
async def analyze_intent(message: str) -> str:
    """Analyze user intent (keyword-based, no intelligence)."""
    # Simple keyword matching
```

**Enhanced with Claude**:
```python
from anthropic import Anthropic
from config.settings import settings

client = Anthropic()

async def analyze_intent(message: str) -> str:
    """Analyze user intent using Claude."""
    
    response = client.messages.create(
        model=settings.aria_model,
        max_tokens=50,
        system="""You are an intent analyzer. Classify the user's intent into one of these categories:
        - remember: User wants to save/store information
        - plan: User wants to create goals/plans
        - research: User wants to search/learn
        - code: User wants coding help
        - emotion: User needs emotional support
        - teach: User wants to learn a concept
        - general: General conversation
        
        Respond with ONLY the category name.""",
        messages=[
            {"role": "user", "content": message}
        ]
    )
    
    return response.content[0].text.strip().lower()
```

### 2. Research Agent

**File**: `agents/research_agent.py`

**Current**:
```python
async def research(query: str) -> str:
    """Perform research (stub only)."""
    return "Research results placeholder"
```

**Enhanced with Claude**:
```python
from anthropic import Anthropic
from config.settings import settings
from tools.web_search import search

client = Anthropic()

async def research(query: str) -> str:
    """Research query using web search and Claude synthesis."""
    
    # 1. Search the web
    search_results = await search(query)
    
    # 2. Use Claude to synthesize
    results_text = "\\n".join([
        f"- {result.get('title', 'N/A')}: {result.get('snippet', 'N/A')}"
        for result in search_results[:5]
    ])
    
    response = client.messages.create(
        model=settings.aria_model,
        max_tokens=500,
        system="You are a research assistant. Synthesize the provided search results into a clear, concise summary.",
        messages=[
            {"role": "user", "content": f"Research this: {query}\\n\\nSearch results:\\n{results_text}"}
        ]
    )
    
    return response.content[0].text
```

### 3. Coding Agent

**File**: `agents/coding_agent.py`

**Current**:
```python
async def generate_code(task: str, context: Dict = None) -> str:
    """Generate code (stub only)."""
    return f"```python\\n# Generated code for: {task}\\npass\\n```"
```

**Enhanced with Claude**:
```python
from anthropic import Anthropic
from config.settings import settings

client = Anthropic()

async def generate_code(task: str, context: Dict = None) -> str:
    """Generate code using Claude."""
    
    context_str = ""
    if context:
        context_str = "Context:\\n" + "\\n".join([
            f"- {k}: {v}" for k, v in context.items()
        ])
    
    response = client.messages.create(
        model=settings.aria_model,
        max_tokens=1000,
        system="""You are an expert Python programmer. Generate clean, well-documented, production-ready code.
        Always include:
        - Full docstrings
        - Type hints
        - Error handling
        - Comments for complex logic""",
        messages=[
            {"role": "user", "content": f"Generate Python code for: {task}\\n\\n{context_str}"}
        ]
    )
    
    log_agent_action("coding_agent", "generate_code", task)
    append_memory("episodic", "current.md", f"Generated code for: {task}")
    
    return response.content[0].text
```

### 4. Teaching Agent

**File**: `agents/teaching_agent.py`

**Current**:
```python
async def explain_concept(concept: str, level: str = "intermediate") -> str:
    """Explain a concept (stub only)."""
    return f"Explanation of {concept} at {level} level"
```

**Enhanced with Claude**:
```python
from anthropic import Anthropic
from config.settings import settings
from memory_engine.reader import read_memory

client = Anthropic()

async def explain_concept(concept: str, level: str = "intermediate") -> str:
    """Explain concept using Claude, adapted to user's learning style."""
    
    # Get user's learning style from memory
    profile = read_memory("core", "psychology.md")
    learning_style = "visual"  # Extract from profile
    
    response = client.messages.create(
        model=settings.aria_model,
        max_tokens=800,
        system=f"""You are an expert teacher. Explain concepts clearly and engagingly.
        User's learning style: {learning_style}
        Complexity level: {level}
        
        Use examples, analogies, and structured explanations appropriate to the learning style.""",
        messages=[
            {"role": "user", "content": f"Explain this concept: {concept}"}
        ]
    )
    
    log_agent_action("teaching_agent", "explain_concept", concept)
    
    return response.content[0].text
```

### 5. Psychology Agent

**File**: `agents/psychology_agent.py`

**Current**:
```python
async def provide_emotional_support(situation: str, emotion: str = None) -> str:
    """Provide support (stub only)."""
    return "I'm here to support you"
```

**Enhanced with Claude**:
```python
from anthropic import Anthropic
from config.settings import settings
from psychology.tracker import track_emotion

client = Anthropic()

async def provide_emotional_support(situation: str, emotion: str = None) -> str:
    """Provide empathetic emotional support using Claude."""
    
    # Track the emotion
    if emotion:
        track_emotion(emotion, intensity=5, trigger=situation)
    
    response = client.messages.create(
        model=settings.aria_model,
        max_tokens=500,
        system="""You are a compassionate and empathetic support companion. 
        Listen carefully, validate feelings, and provide thoughtful guidance.
        Combine warmth with practical wisdom. Suggest coping strategies if appropriate.
        NEVER pretend to be a therapist - you're a supportive friend.""",
        messages=[
            {"role": "user", "content": f"I'm feeling {emotion or 'something'}. Here's the situation: {situation}"}
        ]
    )
    
    log_agent_action("psychology_agent", "provide_emotional_support", situation)
    
    return response.content[0].text
```

### 6. Reflection Agent

**File**: `agents/reflection_agent.py`

**Current**:
```python
async def reflect_on_day() -> str:
    """Reflect on day (stub only)."""
    return "Daily reflection generated"
```

**Enhanced with Claude**:
```python
from anthropic import Anthropic
from config.settings import settings
from memory_engine.reader import read_all_memory
from reflection.engine import run_daily_reflection

client = Anthropic()

async def reflect_on_day() -> str:
    """Generate daily reflection using Claude analysis."""
    
    # Get today's memory
    memory = read_all_memory()
    episodic = read_memory("episodic", "2024-12-19.md")  # Today's date
    
    response = client.messages.create(
        model=settings.aria_model,
        max_tokens=800,
        system="""You are a wise reflective companion. Analyze the user's day and provide:
        1. Key themes and patterns
        2. Emotional insights
        3. Growth opportunities
        4. Tomorrow's focus
        
        Be honest but supportive.""",
        messages=[
            {"role": "user", "content": f"Reflect on my day:\\n{episodic}"}
        ]
    )
    
    # Run structured reflection and append Claude insight
    reflection = await run_daily_reflection()
    reflection += f"\\n\\nClaude's Reflection:\\n{response.content[0].text}"
    
    log_agent_action("reflection_agent", "reflect_on_day", "daily")
    
    return reflection
```

## Advanced: Multi-Turn Conversation

```python
# For persistent conversations in LangGraph
class ConversationManager:
    def __init__(self):
        self.client = Anthropic()
        self.messages = []
    
    async def add_message(self, role: str, content: str):
        """Add message to conversation history."""
        self.messages.append({"role": role, "content": content})
    
    async def get_response(self, system_prompt: str, user_message: str):
        """Get Claude response with history."""
        self.messages.append({"role": "user", "content": user_message})
        
        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1000,
            system=system_prompt,
            messages=self.messages
        )
        
        assistant_message = response.content[0].text
        self.messages.append({"role": "assistant", "content": assistant_message})
        
        return assistant_message
```

## Best Practices

### 1. System Prompts

```python
# Strong system prompts for ARIA agents

ORCHESTRATOR_SYSTEM = """You are ARIA's intent router. You must classify user intent precisely.
Categories: remember, plan, research, code, emotion, teach, general.
Respond with ONLY the category."""

TEACHING_SYSTEM = """You are a patient educator. Explain clearly, use examples.
Adapt to the learner's level. Break complex ideas into steps."""

PSYCHOLOGY_SYSTEM = """You are an empathetic companion, NOT a therapist.
Validate emotions. Offer practical support. Know your limits."""

CODING_SYSTEM = """You are an expert programmer. Generate production-quality code.
Include docstrings, type hints, error handling, comments."""
```

### 2. Token Management

```python
# Monitor token usage
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1000,
    messages=[...]
)

tokens_used = response.usage.input_tokens + response.usage.output_tokens
print(f"Tokens: {tokens_used} | Cost: ${tokens_used * 0.003 / 1000:.4f}")
```

### 3. Error Handling

```python
from anthropic import APIError, AuthenticationError

try:
    response = client.messages.create(...)
except AuthenticationError:
    print("Invalid API key")
except APIError as e:
    print(f"API Error: {e}")
    # Fallback to stub response
    return "Unable to process, please try again"
```

### 4. Async Patterns

```python
from anthropic import Anthropic

# Use in async functions
async def smart_agent(user_message: str) -> str:
    # Note: Anthropic SDK doesn't have native async,
    # but can be called from async with proper handling
    try:
        response = client.messages.create(...)
        return response.content[0].text
    except Exception as e:
        logger.error(f"Error: {e}")
        return "Error processing request"
```

## Integration Checklist

### Phase 1: Core Agents (Priority)
- [ ] Orchestrator (intent analysis)
- [ ] Research Agent (web search)
- [ ] Coding Agent (code generation)

### Phase 2: Support Agents
- [ ] Teaching Agent (explanations)
- [ ] Psychology Agent (support)
- [ ] Reflection Agent (daily insights)

### Phase 3: Remaining Agents
- [ ] Planner Agent (goal planning)
- [ ] Skill Creator Agent (auto-skills)
- [ ] Tool Builder Agent (tool generation)
- [ ] Automation Agent (workflow chaining)

### Phase 4: Testing & Validation
- [ ] Unit tests for each agent
- [ ] Integration tests
- [ ] E2E conversation tests
- [ ] Performance benchmarks

## Cost Estimation

| Component | Estimated Daily Cost |
|-----------|-------------------|
| 100 user messages (avg) | $0.15 |
| Research operations (100) | $0.25 |
| Code generation (50) | $0.50 |
| Teaching explanations (30) | $0.30 |
| **Daily Total** | **~$1.20** |
| **Monthly** | **~$36** |

*Using Claude 3.5 Sonnet pricing*

## Troubleshooting

### Issue: Rate Limit Exceeded
```python
# Solution: Add exponential backoff
import time
import random

def retry_with_backoff(func, max_retries=3):
    for attempt in range(max_retries):
        try:
            return func()
        except RateLimitError:
            wait = 2 ** attempt + random.random()
            time.sleep(wait)
    raise Exception("Max retries exceeded")
```

### Issue: Inconsistent Responses
```python
# Solution: Add temperature control
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1000,
    temperature=0.7,  # 0 = deterministic, 1 = creative
    messages=[...]
)
```

### Issue: Long Latency
```python
# Solution: Use shorter max_tokens and streaming
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=300,  # Shorter response
    stream=True,
    messages=[...]
)

for event in response:
    print(event.delta.text, end="", flush=True)
```

## Next Steps

1. **Add API key to .env**
2. **Start with Orchestrator (easiest integration)**
3. **Test with aria.py in development mode**
4. **Add each agent one by one**
5. **Run full integration tests**
6. **Deploy to production**

## Resources

- [Anthropic Docs](https://docs.anthropic.com)
- [Claude API Reference](https://docs.anthropic.com/claude/reference)
- [Best Practices](https://docs.anthropic.com/claude/docs/guide-to-interacting-with-claude)
- [Cookbook](https://github.com/anthropics/anthropic-cookbook)

---

**Status**: Ready for Integration
**Estimated Time**: 2-4 hours for full integration
**Impact**: Transforms ARIA from framework to intelligent assistant
"""