# 🎓 LangChain Code & Test Generator - Complete Guide

## 📚 Table of Contents
1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Four Implementation Approaches](#implementations)
4. [Prompt Engineering](#prompt-engineering)
5. [Setup & Installation](#setup)
6. [Usage Guide](#usage-guide)
7. [Advanced Topics](#advanced)

---

## 🎯 Overview

This project implements a **two-phase LangChain system** that:

### Phase 1: Code Generation
- Accepts an application goal from the user
- Generates clean, well-commented code
- Supports multiple programming languages
- Uses expert role prompting for quality output

### Phase 2: Unit Test Generation
- Analyzes the generated code
- Creates comprehensive unit tests
- Includes edge case handling
- Uses appropriate testing frameworks

---

## 🏗️ Architecture

```
User Input (Goal + Language)
         ↓
    [Phase 1: Code Generation]
         ↓
    Generated Code
         ↓
    [Phase 2: Test Generation]
         ↓
    Generated Tests + Code
         ↓
    Output (Files / Display)
```

### Core Components

| Component | Purpose |
|-----------|---------|
| **PromptTemplate** | Defines structured prompts with variables |
| **LLMChain** | Chains prompts with LLM calls |
| **SequentialChain** | Links multiple chains together |
| **OpenAI LLM** | Executes the actual generation |

---

## 🚀 Four Implementation Approaches

### 1️⃣ **Basic Implementation**
**File:** `langchain_code_test_generator.py`

```python
# Simplest approach - straightforward code
code_chain = LLMChain(llm=llm, prompt=code_generation_prompt)
test_chain = LLMChain(llm=llm, prompt=test_generation_prompt)

code = code_chain.run(language="Python", goal="...")
test = test_chain.run(language="Python", code=code)
```

**Pros:**
- Easy to understand
- Minimal code
- Good for learning

**Cons:**
- Not reusable
- No error handling
- No file management

---

### 2️⃣ **Object-Oriented (Advanced)**
**File:** `advanced_code_test_generator.py`

```python
chain = CodeTestGeneratorChain(model="gpt-3.5-turbo")
results = chain.run(language="Python", goal="...")
chain.save_results(results)
```

**Pros:**
- Reusable class
- Better organization
- File management included
- Metadata tracking

**Cons:**
- More complex setup
- Requires understanding of OOP

---

### 3️⃣ **Interactive CLI**
**File:** `interactive_generator.py`

```bash
python interactive_generator.py
```

**Pros:**
- User-friendly
- Interactive prompts
- No coding required
- Guided workflow

**Cons:**
- Terminal-only
- Not suitable for automation

---

### 4️⃣ **Sequential Chain**
**File:** `sequential_chain.py`

```python
seq_chain = seq_chain.create_sequential_chain()
results = seq_chain({"language": "Python", "goal": "..."})
```

**Pros:**
- Elegant chaining
- Automatic parameter passing
- Production-ready
- Scalable

**Cons:**
- More verbose setup
- Requires deeper LangChain knowledge

---

## 🧠 Prompt Engineering

### Why Our Prompts Are Effective

#### 1. **Role Definition**
```
"You are an expert software engineer and AI code generator."
```
- Positions the LLM in the correct context
- Activates relevant knowledge domains

#### 2. **Clear Goal Section**
```
<<<USER_GOAL>>>
{goal}
<<<END_USER_GOAL>>>
```
- Uses delimiters to clearly separate user input
- Prevents prompt injection
- Makes goal parsing easier for the LLM

#### 3. **Step-by-Step Instructions**
```
1. Understand the user's goal...
2. Write a working code snippet...
3. Add concise comments...
```
- Breaks down complex task into manageable steps
- Improves output consistency
- Easier to debug if something goes wrong

#### 4. **Output Format Specification**
```
Your answer must be formatted like this:
```{language}
# Your code here
```
```
- Ensures parseable output
- Makes extraction from response easier
- Reduces ambiguity

### Customizing Prompts

#### Example: Make Code More Secure

```python
code_prompt = PromptTemplate(
    input_variables=["language", "goal"],
    template="""
...
# SECURITY REQUIREMENTS
1. Validate all inputs
2. Use safe functions (no eval, exec)
3. Handle errors gracefully
4. Avoid hardcoded credentials
...
"""
)
```

#### Example: Add Performance Requirements

```python
code_prompt = PromptTemplate(
    input_variables=["language", "goal"],
    template="""
...
# PERFORMANCE
1. Use efficient algorithms
2. Minimize memory usage
3. Comment on time complexity
4. Provide optimization opportunities
...
"""
)
```

---

## ⚙️ Setup & Installation

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Set OpenAI API Key

**Option A: Environment Variable (Windows PowerShell)**
```powershell
$env:OPENAI_API_KEY = "sk-your-key-here"
```

**Option B: .env File**
```
# Copy .env.example to .env
copy .env.example .env

# Edit .env
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_TEMPERATURE=0.7
```

**Option C: Code**
```python
from langchain.llms import OpenAI
llm = OpenAI(api_key="sk-your-key-here")
```

### Step 3: Verify Installation

```python
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.llms import OpenAI
print("✅ All imports successful!")
```

---

## 📖 Usage Guide

### Basic Usage

```bash
# Interactive mode
python interactive_generator.py

# Automated mode
python advanced_code_test_generator.py
```

### Programmatic Usage

```python
from advanced_code_test_generator import CodeTestGeneratorChain

# Create chain
chain = CodeTestGeneratorChain(model="gpt-3.5-turbo", temperature=0.7)

# Generate code and tests
results = chain.run(
    language="Python",
    goal="write a function that finds the median of a list"
)

# Access results
print("Code:", results["code"])
print("Test:", results["test"])

# Save to files
chain.save_results(results)
```

### Custom Workflow

```python
from advanced_code_test_generator import CodeTestGeneratorChain

chain = CodeTestGeneratorChain()

# Generate multiple variations
for language in ["Python", "JavaScript"]:
    results = chain.run(
        language=language,
        goal="write a function that sorts an array"
    )
    chain.save_results(results)
```

---

## 🎓 Advanced Topics

### Changing LLM Models

```python
# Use GPT-4 (more powerful, more expensive)
chain = CodeTestGeneratorChain(model="gpt-4-turbo")

# Use GPT-3.5-turbo (cheaper, faster)
chain = CodeTestGeneratorChain(model="gpt-3.5-turbo")
```

### Temperature Control

```python
# Conservative (predictable output)
chain = CodeTestGeneratorChain(temperature=0.3)

# Creative (more diverse output)
chain = CodeTestGeneratorChain(temperature=0.9)
```

### Error Handling

```python
try:
    results = chain.run(language="Python", goal="...")
    if results:
        chain.save_results(results)
    else:
        print("Failed to generate results")
except Exception as e:
    print(f"Error: {e}")
    # Add logging, retry logic, etc.
```

### Batch Processing

```python
goals = [
    "write a function that calculates factorial",
    "write a function that checks if a number is prime",
    "write a function that reverses a list"
]

chain = CodeTestGeneratorChain()

for goal in goals:
    print(f"\nProcessing: {goal}")
    results = chain.run(language="Python", goal=goal)
    chain.save_results(results)
```

### Adding Custom Prompts

```python
from langchain.prompts import PromptTemplate

class CustomCodeTestGenerator(CodeTestGeneratorChain):
    def _setup_prompts(self):
        # Override to add custom requirements
        self.code_prompt = PromptTemplate(
            input_variables=["language", "goal"],
            template="""
            ... custom template ...
            """
        )
```

### Monitoring & Logging

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

chain = CodeTestGeneratorChain()
logger.info("Starting code generation")
results = chain.run(language="Python", goal="...")
logger.info(f"Generated {len(results['code'])} chars of code")
```

---

## 📊 Performance Considerations

### Cost Estimation

| Model | Input Cost | Output Cost |
|-------|-----------|------------|
| gpt-3.5-turbo | $0.50/1M | $1.50/1M |
| gpt-4 | $30/1M | $60/1M |
| gpt-4-turbo | $10/1M | $30/1M |

### Token Usage Example

```
Typical execution:
- Code generation: ~200 input + ~300 output tokens
- Test generation: ~500 input + ~200 output tokens
- Total: ~1,200 tokens per execution
- Cost: ~$0.001-0.003 per execution
```

### Optimization Tips

1. **Use gpt-3.5-turbo for most tasks**
2. **Lower temperature for simpler goals** (faster, cheaper)
3. **Batch similar requests together**
4. **Cache prompts for repeated goals**
5. **Use shorter, clearer goal descriptions**

---

## 🆘 Troubleshooting

### "No API key provided"
```bash
# Windows PowerShell
$env:OPENAI_API_KEY = "sk-..."

# Or use .env file
echo 'OPENAI_API_KEY=sk-...' > .env
```

### "Rate limit exceeded"
```python
import time
time.sleep(60)  # Wait before retrying
```

### "Context length exceeded"
```python
# Use shorter goal descriptions
chain.run(
    language="Python",
    goal="sum of list"  # Instead of very long description
)
```

### "Import errors"
```bash
pip install --upgrade langchain openai
```

---

## 📝 File Reference

| File | Purpose | Complexity |
|------|---------|-----------|
| `langchain_code_test_generator.py` | Basic implementation | ⭐ Beginner |
| `advanced_code_test_generator.py` | OOP approach | ⭐⭐⭐ Intermediate |
| `interactive_generator.py` | CLI interface | ⭐⭐ Intermediate |
| `sequential_chain.py` | Advanced chaining | ⭐⭐⭐⭐ Advanced |
| `demo_examples.py` | Usage examples | ⭐⭐ Intermediate |
| `requirements.txt` | Dependencies | N/A |
| `.env.example` | Configuration template | N/A |

---

## 🎓 Learning Path

1. **Start Here:** Read this guide
2. **Week 1:** Run `interactive_generator.py`
3. **Week 2:** Study `advanced_code_test_generator.py`
4. **Week 3:** Experiment with custom prompts
5. **Week 4:** Implement `sequential_chain.py` improvements
6. **Week 5:** Build your own variations

---

## 🔗 Resources

- [LangChain Docs](https://docs.langchain.com/)
- [OpenAI API Docs](https://platform.openai.com/docs/)
- [Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [LangChain YouTube](https://www.youtube.com/@LangChain)

---

## 📝 Notes

- Always secure your API keys
- Monitor your OpenAI usage
- Test locally before production
- Version your generated code
- Document your custom prompts

---

**Created for LangChain Learning Course - November 2025**
