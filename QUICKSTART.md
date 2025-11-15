# 🚀 Quick Start Guide

Get up and running in 5 minutes!

## Step 1: Install Dependencies (1 min)

```bash
pip install -r requirements.txt
```

## Step 2: Set API Key (1 min)

**Windows PowerShell:**
```powershell
$env:OPENAI_API_KEY = "your-api-key-here"
```

## Step 3: Choose Your Approach

### 🎯 Option A: Interactive (Easiest)
```bash
python interactive_generator.py
```
- Guided prompts
- No coding needed
- Perfect for trying it out

### 💻 Option B: Programmatic (Most Flexible)
```bash
python advanced_code_test_generator.py
```
- Reusable class
- Saves to files
- Customize easily

### ⚡ Option C: Sequential (Most Elegant)
```bash
python sequential_chain.py
```
- Chains operations
- Production-ready
- Advanced features

## Step 4: Try It Out! (3 min)

### Quick Test in Python

```python
from advanced_code_test_generator import CodeTestGeneratorChain

# Create generator
gen = CodeTestGeneratorChain()

# Generate code and tests
results = gen.run(
    language="Python",
    goal="write a function that checks if a number is prime"
)

# Save results
gen.save_results(results)
```

### Or Use Interactive Mode

```bash
python interactive_generator.py

# Follow prompts:
# 1. Choose Python
# 2. Enter goal
# 3. Review output
# 4. Save files
```

## 📁 Output Files

- `generated_code.{ext}` - Your generated code
- `generated_test.{ext}` - Your unit tests
- `metadata_*.json` - Execution info

## 🎓 Next Steps

1. Try different programming languages
2. Experiment with custom prompts
3. Batch generate multiple tasks
4. Integrate into your workflow

## ❓ Issues?

- Check `.env` file is created and has your API key
- Run: `pip install --upgrade langchain openai`
- Ensure internet connection (OpenAI API calls)
- Check API key is valid

## 📚 Full Documentation

See `README.md` and `COMPLETE_GUIDE.md` for detailed information.

---

**Ready? Start with:** `python interactive_generator.py`
