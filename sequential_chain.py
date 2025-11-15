"""
LangChain Sequential Chain Implementation

This module demonstrates how to use LangChain's SequentialChain to chain
multiple operations together in a single workflow.

SequentialChain allows outputs from one chain to become inputs to the next,
creating a seamless multi-step pipeline.
"""

from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain
from langchain_openai import ChatOpenAI
from typing import Dict
import os


class SequentialCodeTestChain:
    """
    Implements the two-phase code and test generation using SequentialChain.
    
    This approach chains the operations so the output of Phase 1 (code)
    automatically becomes the input to Phase 2 (test generation).
    """
    
    def __init__(self, model: str = "gpt-3.5-turbo", temperature: float = 0.7):
        """
        Initialize the sequential chain.
        
        Args:
            model (str): OpenAI model to use
            temperature (float): Temperature parameter for LLM
        """
        self.llm = ChatOpenAI(model=model, temperature=temperature)
        self.model = model
        self.temperature = temperature
    
    def create_sequential_chain(self):
        """
        Create the sequential chain that connects both phases.
        
        Returns:
            SequentialChain: A chain that generates code then tests in sequence
        """
        
        # Phase 1: Code Generation Prompt
        code_prompt = PromptTemplate(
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
```{language}
# Your code here
```
"""
        )
        
        # Phase 2: Unit Test Generation Prompt
        # Note: Uses 'code' variable from Phase 1 output
        test_prompt = PromptTemplate(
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
        
        # Create individual chains
        code_chain = LLMChain(llm=self.llm, prompt=code_prompt, output_key="code")
        test_chain = LLMChain(llm=self.llm, prompt=test_prompt, output_key="test")
        
        # Create sequential chain
        # The 'code' output from code_chain becomes the 'code' input to test_chain
        sequential_chain = SequentialChain(
            chains=[code_chain, test_chain],
            input_variables=["language", "goal"],
            output_variables=["code", "test"],
            verbose=True  # Set to False to disable detailed logging
        )
        
        return sequential_chain
    
    def run(self, language: str, goal: str) -> Dict:
        """
        Execute the sequential chain.
        
        Args:
            language (str): Programming language
            goal (str): Application goal
            
        Returns:
            dict: Dictionary with 'code' and 'test' keys
        """
        
        print(f"\n{'='*80}")
        print("🔗 SEQUENTIAL CHAIN EXECUTION")
        print('='*80)
        print(f"Language: {language}")
        print(f"Goal: {goal}")
        print(f"Model: {self.model}")
        print('='*80 + "\n")
        
        # Create and run the sequential chain
        seq_chain = self.create_sequential_chain()
        
        try:
            results = seq_chain({"language": language, "goal": goal})
            
            print(f"\n{'='*80}")
            print("✅ SEQUENTIAL CHAIN COMPLETED")
            print('='*80)
            print("\n📝 GENERATED CODE:")
            print("-"*80)
            print(results.get("code", "No code generated").strip())
            print("-"*80)
            
            print("\n🧪 GENERATED TEST:")
            print("-"*80)
            print(results.get("test", "No test generated").strip())
            print("-"*80)
            
            return {
                "language": language,
                "goal": goal,
                "code": results.get("code", "").strip(),
                "test": results.get("test", "").strip()
            }
        
        except Exception as e:
            print(f"❌ Error executing sequential chain: {str(e)}")
            return None
    
    def save_results(self, results: Dict) -> None:
        """Save results to files."""
        if not results:
            return
        
        language = results["language"]
        ext_map = {
            "Python": "py",
            "JavaScript": "js",
            "Java": "java",
            "C++": "cpp",
            "TypeScript": "ts",
            "Go": "go",
        }
        
        ext = ext_map.get(language, "txt")
        
        code_file = f"seq_generated_code.{ext}"
        test_file = f"seq_generated_test.{ext}"
        
        with open(code_file, "w", encoding="utf-8") as f:
            f.write(results["code"])
        
        with open(test_file, "w", encoding="utf-8") as f:
            f.write(results["test"])
        
        print(f"\n💾 Results saved:")
        print(f"   Code: {os.path.abspath(code_file)}")
        print(f"   Test: {os.path.abspath(test_file)}")


# ============================================================================
# EXAMPLE USAGE: Comparing Sequential vs Individual Chains
# ============================================================================

def compare_implementations():
    """
    Demonstrates the difference between sequential and individual chains.
    """
    
    print("\n" + "="*80)
    print("📊 SEQUENTIAL CHAIN vs INDIVIDUAL CHAINS")
    print("="*80)
    
    print("\n✨ Benefits of Sequential Chain:")
    print("  1. Automatic parameter passing between chains")
    print("  2. Variables from one chain output automatically feed into the next")
    print("  3. Cleaner, more maintainable code for complex pipelines")
    print("  4. Built-in error handling for the entire pipeline")
    print("  5. Better for multi-step workflows")
    
    print("\n📋 Example Flow:")
    print("  Phase 1 Output: {code: '...'}")
    print("       ↓")
    print("  Automatically passed to Phase 2")
    print("       ↓")
    print("  Phase 2 processes code parameter")
    print("       ↓")
    print("  Final Output: {code: '...', test: '...'}")


def main():
    """Main execution."""
    
    compare_implementations()
    
    print(f"\n{'='*80}")
    print("🚀 SEQUENTIAL CHAIN DEMO")
    print('='*80 + "\n")
    
    # Initialize sequential chain
    seq_chain = SequentialCodeTestChain(
        model="gpt-3.5-turbo",
        temperature=0.7
    )
    
    # Run with example inputs
    language = "Python"
    goal = "write a function that reverses a string"
    
    results = seq_chain.run(language=language, goal=goal)
    
    if results:
        seq_chain.save_results(results)
        print(f"\n{'='*80}")
        print("✨ PROCESS COMPLETED SUCCESSFULLY!")
        print('='*80)


if __name__ == "__main__":
    main()
