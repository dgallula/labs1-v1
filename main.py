"""
LangChain Two-Phase Code Generation and Testing System - FIXED VERSION
Compatible avec LangChain 1.0+

This script implements a LangChain chain that:
1. Generates code based on a user-provided application goal
2. Creates unit tests for the generated code
"""

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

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
[USER_GOAL]
{goal}
[END_USER_GOAL]

# INSTRUCTIONS
Follow these steps carefully:
1. Understand the user's goal and identify the main logic required.
2. Write a working {language} code snippet that achieves this goal.
3. Add concise comments explaining the key parts of the logic.
4. Avoid placeholders or pseudo-code - write executable code only.
5. Include minimal imports necessary.
6. Output only the code, enclosed between triple backticks and the language name.

# OUTPUT FORMAT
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
You are given a piece of code, and your task is to write a unit test for it.

---
# ROLE
You are a testing expert specialized in writing robust and clear unit tests using the best testing framework for {language}.

# INPUT CODE
The following code was generated in the first step:
[CODE]
{code}
[END_CODE]

# INSTRUCTIONS
1. Analyze the given code and identify its key functions and expected behavior.
2. Write a unit test that:
   - Validates correct functionality
   - Handles at least one edge case
   - Includes meaningful assertions
3. Use the most standard testing framework for {language} (e.g., unittest for Python, Jest for JavaScript, etc.)
4. Output only the test code enclosed between triple backticks and the language name.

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
    
    # ========================================================================
    # PHASE 1: Code Generation
    # ========================================================================
    
    print("=" * 80)
    print("PHASE 1: CODE GENERATION")
    print("=" * 80)
    
    print(f"\n📝 Language: {language}")
    print(f"🎯 Goal: {goal}\n")
    print("⏳ Generating code...\n")
    
    # Execute Phase 1
    code_response = code_chain.invoke({"language": language, "goal": goal})
    code_result = code_response.content if hasattr(code_response, 'content') else str(code_response)
    
    print("✅ CODE GENERATED:")
    print("-" * 80)
    print(code_result)
    print("-" * 80)
    
    # ========================================================================
    # PHASE 2: Unit Test Generation
    # ========================================================================
    
    print("\n" + "=" * 80)
    print("PHASE 2: UNIT TEST GENERATION")
    print("=" * 80 + "\n")
    print("⏳ Generating unit tests...\n")
    
    # Execute Phase 2
    test_response = test_chain.invoke({"language": language, "code": code_result})
    test_result = test_response.content if hasattr(test_response, 'content') else str(test_response)
    
    print("✅ UNIT TEST GENERATED:")
    print("-" * 80)
    print(test_result)
    print("-" * 80)
    
    # ========================================================================
    # SAVE RESULTS TO FILES
    # ========================================================================
    
    save_results_to_files(language, code_result, test_result)
    
    return {
        "language": language,
        "goal": goal,
        "generated_code": code_result,
        "generated_test": test_result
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
        print("1. Set OPENAI_API_KEY in .env file")
        print("2. Installed required packages: pip install langchain langchain-openai langchain-core python-dotenv")
