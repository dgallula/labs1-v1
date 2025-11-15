"""
LangChain Two-Phase Code Generation and Testing System

This script implements a LangChain chain that:
1. Generates code based on a user-provided application goal
2. Creates unit tests for the generated code

Author: AI Assistant
Date: November 2025
"""

from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI
import os

# ============================================================================
# PHASE 1: CODE GENERATION PROMPT
# ============================================================================

code_generation_prompt = PromptTemplate(
    input_variables=["language", "goal"],
    template="""
You are an expert software engineer and AI code generator.
Your goal is to produce clean, efficient, and commented code that fulfills the user's application goal.

---
# ROLE
You are a {language} senior developer specialized in writing readable and modular code with best practices.

# GOAL
Write code that achieves the following user objective:
<<<USER_GOAL>>>
{goal}
<<<END_USER_GOAL>>>

# INSTRUCTIONS
Follow these steps carefully:
1. Understand the user's goal and identify the main logic required.
2. Write a working {language} code snippet that achieves this goal.
3. Add concise comments explaining the key parts of the logic.
4. Avoid placeholders or pseudo-code — write executable code only.
5. Include minimal imports necessary.
6. Output only the code, enclosed between ```{language}``` delimiters.

# OUTPUT FORMAT
Your answer must be formatted like this:
```{language}
# Your code here
```
"""
)

# ============================================================================
# PHASE 2: UNIT TEST GENERATION PROMPT
# ============================================================================

test_generation_prompt = PromptTemplate(
    input_variables=["language", "code"],
    template="""
You are an expert QA engineer and unit testing specialist.
You are given a piece of code, and your task is to write **a unit test** for it.

---
# ROLE
You are a testing expert specialized in writing robust and clear unit tests using the best testing framework for {language}.

# INPUT CODE
The following code was generated in the first step:
<<<CODE>>>
{code}
<<<END_CODE>>>

# INSTRUCTIONS
1. Analyze the given code and identify its key functions and expected behavior.
2. Write a unit test that:
   - Validates correct functionality
   - Handles at least one edge case
   - Includes meaningful assertions
3. Use the most standard testing framework for {language} (e.g., unittest for Python, Jest for JavaScript, etc.)
4. Output only the test code enclosed between ```{language}``` delimiters.

# OUTPUT FORMAT
```{language}
# unit test code
```
"""
)

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def create_code_and_test_chain():
    """
    Creates and executes a two-phase LangChain:
    Phase 1: Generate code from user goal
    Phase 2: Generate unit tests for the generated code
    """
    
    # Initialize LLM (requires OPENAI_API_KEY environment variable)
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    
    # Define the application goal
    language = "Python"
    goal = "write a function that calculates the average of a list of numbers"
    
    # Create chains using LCEL (LangChain Expression Language)
    code_chain = code_generation_prompt | llm
    test_chain = test_generation_prompt | llm
    
    print("=" * 80)
    print("PHASE 1: CODE GENERATION")
    print("=" * 80)
    
    print(f"\n📝 Language: {language}")
    print(f"🎯 Goal: {goal}\n")
    print("⏳ Generating code...\n")
    
    # Execute Phase 1
    code_result = code_chain.invoke({"language": language, "goal": goal})
    code_text = code_result.content if hasattr(code_result, 'content') else str(code_result)
    
    print("✅ CODE GENERATED:")
    print("-" * 80)
    print(code_text)
    print("-" * 80)
    
    # ========================================================================
    # PHASE 2: Unit Test Generation
    # ========================================================================
    
    print("\n" + "=" * 80)
    print("PHASE 2: UNIT TEST GENERATION")
    print("=" * 80 + "\n")
    print("⏳ Generating unit tests...\n")
    
    # Execute Phase 2
    test_result = test_chain.invoke({"language": language, "code": code_text})
    test_text = test_result.content if hasattr(test_result, 'content') else str(test_result)
    
    print("✅ UNIT TEST GENERATED:")
    print("-" * 80)
    print(test_text)
    print("-" * 80)
    
    # ========================================================================
    # SAVE RESULTS TO FILES
    # ========================================================================
    
    save_results_to_files(language, code_text, test_text)
    
    return {
        "language": language,
        "goal": goal,
        "generated_code": code_text,
        "generated_test": test_text
    }


def save_results_to_files(language: str, code: str, test: str):
    """
    Saves generated code and tests to separate files.
    
    Args:
        language (str): Programming language (e.g., "Python")
        code (str): Generated code
        test (str): Generated test code
    """
    
    # Determine file extensions
    extension_map = {
        "Python": "py",
        "JavaScript": "js",
        "Java": "java",
        "C++": "cpp",
        "Go": "go"
    }
    
    ext = extension_map.get(language, "txt")
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Save generated code
    code_file = os.path.join(current_dir, f"generated_code.{ext}")
    with open(code_file, "w", encoding="utf-8") as f:
        f.write(code)
    print(f"\n💾 Generated code saved to: {code_file}")
    
    # Save generated test
    test_file = os.path.join(current_dir, f"generated_test.{ext}")
    with open(test_file, "w", encoding="utf-8") as f:
        f.write(test)
    print(f"💾 Generated test saved to: {test_file}")


if __name__ == "__main__":
    try:
        # Execute the two-phase chain
        results = create_code_and_test_chain()
        
        print("\n" + "=" * 80)
        print("✨ PROCESS COMPLETED SUCCESSFULLY!")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("\nMake sure you have:")
        print("1. Set OPENAI_API_KEY environment variable")
        print("2. Installed required packages: pip install langchain openai")
