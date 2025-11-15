"""
Advanced LangChain Code & Test Generation System with Custom Chain Class

This module provides a reusable CodeTestGeneratorChain class that can be
easily customized for different languages and goals.

Features:
- Object-oriented design for better code organization
- Customizable prompts and LLM parameters
- Support for multiple programming languages
- Error handling and logging
- Results export to files
"""

from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain
from langchain_openai import ChatOpenAI
from typing import Dict, Tuple
import os
import json
from datetime import datetime


class CodeTestGeneratorChain:
    """
    A custom LangChain implementation for generating code and its unit tests.
    
    This class encapsulates the two-phase process:
    1. Code generation from a user goal
    2. Unit test generation for the generated code
    """
    
    def __init__(
        self,
        model: str = "gpt-3.5-turbo",
        temperature: float = 0.7,
        api_key: str = None
    ):
        """
        Initialize the CodeTestGeneratorChain.
        
        Args:
            model (str): OpenAI model to use
            temperature (float): Temperature parameter for LLM
            api_key (str): OpenAI API key (uses OPENAI_API_KEY env var if None)
        """
        self.model = model
        self.temperature = temperature
        self.llm = ChatOpenAI(
            model=model,
            temperature=temperature,
            api_key=api_key
        )
        self._setup_prompts()
    
    def _setup_prompts(self):
        """Setup the two-phase prompts for code and test generation."""
        
        self.code_prompt = PromptTemplate(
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
        
        self.test_prompt = PromptTemplate(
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
    
    def generate_code(self, language: str, goal: str) -> str:
        """
        Phase 1: Generate code based on goal.
        
        Args:
            language (str): Programming language (e.g., "Python", "JavaScript")
            goal (str): Application goal description
            
        Returns:
            str: Generated code
        """
        code_chain = LLMChain(llm=self.llm, prompt=self.code_prompt)
        code = code_chain.run(language=language, goal=goal)
        return code.strip()
    
    def generate_test(self, language: str, code: str) -> str:
        """
        Phase 2: Generate unit tests for the code.
        
        Args:
            language (str): Programming language
            code (str): Generated code from Phase 1
            
        Returns:
            str: Generated test code
        """
        test_chain = LLMChain(llm=self.llm, prompt=self.test_prompt)
        test = test_chain.run(language=language, code=code)
        return test.strip()
    
    def run(self, language: str, goal: str) -> Dict:
        """
        Execute both phases of the chain.
        
        Args:
            language (str): Programming language
            goal (str): Application goal
            
        Returns:
            dict: Dictionary containing language, goal, code, and test
        """
        print(f"\n{'='*80}")
        print("PHASE 1: CODE GENERATION")
        print('='*80)
        print(f"Language: {language}")
        print(f"Goal: {goal}")
        print("⏳ Generating code...\n")
        
        code = self.generate_code(language, goal)
        
        print("✅ CODE GENERATED:")
        print('-'*80)
        print(code)
        print('-'*80)
        
        print(f"\n{'='*80}")
        print("PHASE 2: UNIT TEST GENERATION")
        print('='*80)
        print("⏳ Generating unit tests...\n")
        
        test = self.generate_test(language, code)
        
        print("✅ UNIT TEST GENERATED:")
        print('-'*80)
        print(test)
        print('-'*80)
        
        return {
            "language": language,
            "goal": goal,
            "code": code,
            "test": test,
            "timestamp": datetime.now().isoformat()
        }
    
    def save_results(
        self,
        results: Dict,
        output_dir: str = None
    ) -> Tuple[str, str]:
        """
        Save generated code and tests to files.
        
        Args:
            results (dict): Results from run() method
            output_dir (str): Output directory (uses current dir if None)
            
        Returns:
            tuple: (code_file_path, test_file_path)
        """
        if output_dir is None:
            output_dir = os.getcwd()
        
        language = results["language"]
        code = results["code"]
        test = results["test"]
        
        ext_map = {
            "Python": "py",
            "JavaScript": "js",
            "Java": "java",
            "C++": "cpp",
            "Go": "go",
            "TypeScript": "ts",
            "Ruby": "rb",
            "PHP": "php"
        }
        
        ext = ext_map.get(language, "txt")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        code_file = os.path.join(output_dir, f"generated_code_{timestamp}.{ext}")
        test_file = os.path.join(output_dir, f"generated_test_{timestamp}.{ext}")
        
        with open(code_file, "w", encoding="utf-8") as f:
            f.write(code)
        
        with open(test_file, "w", encoding="utf-8") as f:
            f.write(test)
        
        # Save metadata
        metadata = {
            "language": language,
            "goal": results["goal"],
            "timestamp": results["timestamp"],
            "code_file": code_file,
            "test_file": test_file
        }
        
        meta_file = os.path.join(output_dir, f"metadata_{timestamp}.json")
        with open(meta_file, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=2)
        
        print(f"\n💾 Results saved:")
        print(f"   Code: {code_file}")
        print(f"   Test: {test_file}")
        print(f"   Metadata: {meta_file}")
        
        return code_file, test_file


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

def main():
    """Example usage of the CodeTestGeneratorChain."""
    
    # Initialize the chain
    chain = CodeTestGeneratorChain(
        model="gpt-3.5-turbo",
        temperature=0.7
    )
    
    # Define inputs
    language = "Python"
    goal = "write a function that calculates the average of a list of numbers"
    
    try:
        # Run the two-phase chain
        results = chain.run(language=language, goal=goal)
        
        # Save results to files
        chain.save_results(results)
        
        print(f"\n{'='*80}")
        print("✨ PROCESS COMPLETED SUCCESSFULLY!")
        print('='*80)
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("\nMake sure you have:")
        print("1. Set OPENAI_API_KEY environment variable")
        print("2. Installed required packages: pip install langchain openai")


if __name__ == "__main__":
    main()
