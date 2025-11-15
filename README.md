# LangChain Code & Test Generator

A comprehensive two-phase LangChain application that automatically generates code and unit tests based on user-defined application goals.

## 📋 Features

### Phase 1: Code Generation
- Takes a user-defined application goal as input
- Generates clean, efficient, and well-commented code
- Supports multiple programming languages
- Uses expert role prompting for high-quality output

### Phase 2: Unit Test Generation
- Analyzes generated code from Phase 1
- Creates comprehensive unit tests
- Handles edge cases
- Uses appropriate testing frameworks for each language

### Supported Languages
- Python
- JavaScript
- TypeScript
- Java
- C++
- Go
- Ruby
- PHP
- C#
- Rust

## 📁 Project Structure

```
labs1 v1/
├── langchain_code_test_generator.py    # Basic implementation
├── advanced_code_test_generator.py     # Object-oriented with CodeTestGeneratorChain class
├── interactive_generator.py             # Interactive CLI interface
├── requirements.txt                     # Python dependencies
└── README.md                            # This file
```

## 🚀 Quick Start

### 1. Installation

Install required dependencies:

```bash
pip install -r requirements.txt
```

### 2. Setup OpenAI API Key

Set your OpenAI API key as an environment variable:

**On Windows PowerShell:**
```powershell
$env:OPENAI_API_KEY = "your-api-key-here"
```

**Or create a `.env` file:**
```
OPENAI_API_KEY=your-api-key-here
```

### 3. Run the Application

Choose one of three implementations:

#### Option A: Basic Implementation
```bash
python langchain_code_test_generator.py
```

#### Option B: Advanced (Object-Oriented)
```bash
python advanced_code_test_generator.py
```

#### Option C: Interactive Mode
```bash
python interactive_generator.py
```

## 📖 Usage Examples

### Basic Usage

```python
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.llms import OpenAI

llm = OpenAI(model="gpt-3.5-turbo")

code_chain = LLMChain(llm=llm, prompt=code_generation_prompt)
code_result = code_chain.run(
    language="Python", 
    goal="write a function that calculates the average of a list of numbers"
)

test_chain = LLMChain(llm=llm, prompt=test_generation_prompt)
test_result = test_chain.run(language="Python", code=code_result)

print("Generated Code:")
print(code_result)
print("\nGenerated Test:")
print(test_result)
```

### Advanced Usage with Class

```python
from advanced_code_test_generator import CodeTestGeneratorChain

chain = CodeTestGeneratorChain(model="gpt-3.5-turbo", temperature=0.7)

results = chain.run(
    language="Python",
    goal="write a function that calculates the average of a list of numbers"
)

# Save results
chain.save_results(results)
```

### Interactive Usage

```bash
python interactive_generator.py
```

Follow the prompts to:
1. Select a programming language
2. Enter your application goal
3. Confirm inputs
4. Review generated code and tests
5. Optionally save results to files

## 🧠 Prompt Engineering Details

### Code Generation Prompt

The code generation prompt uses:
- **Role Definition**: Positions the LLM as an expert senior developer
- **Clear Goal**: Uses `<<<USER_GOAL>>>` delimiters for explicit goal marking
- **Step-by-Step Instructions**: Structured guidelines for code generation
- **Output Format**: Specifies code block format with language markers
- **Constraints**: Ensures executable, commented code without placeholders

### Test Generation Prompt

The test generation prompt includes:
- **Role Definition**: Positions the LLM as a QA testing expert
- **Input Context**: Uses `<<<CODE>>>` delimiters to clearly separate code input
- **Test Requirements**: Specifies functionality testing and edge case handling
- **Framework Selection**: Automatically selects appropriate testing framework
- **Output Format**: Specifies code block format for test code

## 💡 Why These Prompts Work

| Technique | Application |
|-----------|-------------|
| **Wording** | Clear expert roles ("You are a {language} senior developer…") |
| **Delimiters** | Uses `<<<...>>>` to clearly separate inputs from instructions |
| **Roles & Goals** | Each phase has distinct role (developer vs. tester) |
| **Step-by-Step** | Instructions follow logical order for clarity |
| **Variable Parameterization** | `{language}` and `{goal}` allow dynamic customization |
| **Structured Output** | Consistent format with language specification |
| **Input/Output Prompting** | Clear distinction between what's being processed and what's expected |

## 🔧 Customization

### Change LLM Model

```python
chain = CodeTestGeneratorChain(
    model="gpt-4-turbo",  # Use GPT-4 instead of 3.5
    temperature=0.5
)
```

### Modify Prompts

Edit the template strings in `_setup_prompts()` method to customize:
- Tone and style
- Additional requirements
- Language-specific guidelines
- Output format preferences

### Add New Languages

Update the `ext_map` dictionary in `save_results()` method:

```python
ext_map = {
    "Python": "py",
    "MyNewLanguage": "custom",  # Add here
    ...
}
```

## 📊 Output Files

When saving results, the application generates:

- `generated_code.{ext}` - The generated application code
- `generated_test.{ext}` - The generated unit tests
- `metadata_{timestamp}.json` - Execution metadata (when using advanced version)

## ⚠️ Important Notes

1. **API Costs**: Each execution uses OpenAI API credits. Monitor your usage.
2. **Token Limits**: Very complex goals may exceed context windows. Keep goals concise.
3. **Quality**: Results quality depends on:
   - Clarity of the goal description
   - Model selection (GPT-4 vs 3.5-turbo)
   - Temperature settings

## 🐛 Troubleshooting

### "Error: No API key provided"
```bash
# Set environment variable
$env:OPENAI_API_KEY = "sk-..."
```

### "ModuleNotFoundError: No module named 'langchain'"
```bash
pip install langchain openai
```

### "Rate limit exceeded"
- Wait a few moments before retrying
- Consider using lower temperature for faster processing
- Check OpenAI account usage limits

## 📚 Additional Resources

- [LangChain Documentation](https://docs.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)

## 📝 Example Execution

```
========================================================================
🚀 LangChain CODE & TEST GENERATOR - INTERACTIVE MODE
========================================================================

Supported Languages:
  1. Python
  2. JavaScript
  ...

Select a language (enter number or name): 1
Enter your application goal:
Example: 'write a function that calculates the average of a list of numbers'

🎯 Goal: write a function that filters a list for even numbers

PHASE 1: CODE GENERATION
Language: Python
Goal: write a function that filters a list for even numbers
⏳ Generating code...

✅ CODE GENERATED:
def filter_even_numbers(numbers):
    """
    Filters a list and returns only even numbers.
    
    Args:
        numbers: List of integers
    
    Returns:
        List of even numbers
    """
    return [num for num in numbers if num % 2 == 0]

PHASE 2: UNIT TEST GENERATION
⏳ Generating unit tests...

✅ UNIT TEST GENERATED:
import unittest

class TestFilterEvenNumbers(unittest.TestCase):
    def test_with_mixed_numbers(self):
        result = filter_even_numbers([1, 2, 3, 4, 5, 6])
        self.assertEqual(result, [2, 4, 6])
    
    def test_with_all_even(self):
        result = filter_even_numbers([2, 4, 6])
        self.assertEqual(result, [2, 4, 6])
    
    def test_with_all_odd(self):
        result = filter_even_numbers([1, 3, 5])
        self.assertEqual(result, [])
    
    def test_with_empty_list(self):
        result = filter_even_numbers([])
        self.assertEqual(result, [])

💾 Save results to files? (y/n): y

✅ Results saved:
   Code: generated_code.py
   Test: generated_test.py
```

## 📄 License

This project is provided as-is for educational purposes.

## 👥 Author

Created for LangChain course exercises - November 2025
