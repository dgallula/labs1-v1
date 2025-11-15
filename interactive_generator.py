"""
Interactive LangChain Code & Test Generator

This script provides an interactive CLI interface to generate code and tests
with full customization of language and application goals.
"""

from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from typing import Dict
import os
import sys


class InteractiveCodeTestGenerator:
    """Interactive interface for code and test generation."""
    
    SUPPORTED_LANGUAGES = [
        "Python",
        "JavaScript",
        "Java",
        "C++",
        "TypeScript",
        "Go",
        "Ruby",
        "PHP",
        "C#",
        "Rust"
    ]
    
    def __init__(self):
        """Initialize the interactive generator."""
        self.llm = None
        self.code_chain = None
        self.test_chain = None
        self._setup_chains()
    
    def _setup_chains(self):
        """Setup LLM and chains."""
        try:
            self.llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=0.7
            )
            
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
            
            self.code_chain = LLMChain(llm=self.llm, prompt=code_prompt)
            self.test_chain = LLMChain(llm=self.llm, prompt=test_prompt)
            
        except Exception as e:
            print(f"❌ Error initializing chains: {str(e)}")
            sys.exit(1)
    
    def display_welcome(self):
        """Display welcome message."""
        print("\n" + "="*80)
        print("🚀 LangChain CODE & TEST GENERATOR - INTERACTIVE MODE")
        print("="*80)
        print("\nThis tool generates code from your goal and creates unit tests for it.")
        print("Powered by LangChain and OpenAI.\n")
    
    def get_language_selection(self) -> str:
        """Get programming language selection from user."""
        print("Supported Languages:")
        for i, lang in enumerate(self.SUPPORTED_LANGUAGES, 1):
            print(f"  {i}. {lang}")
        
        while True:
            try:
                choice = input("\nSelect a language (enter number or name): ").strip()
                
                # Try as number
                if choice.isdigit():
                    idx = int(choice) - 1
                    if 0 <= idx < len(self.SUPPORTED_LANGUAGES):
                        return self.SUPPORTED_LANGUAGES[idx]
                
                # Try as name
                for lang in self.SUPPORTED_LANGUAGES:
                    if lang.lower() == choice.lower():
                        return lang
                
                print("❌ Invalid selection. Please try again.")
            
            except KeyboardInterrupt:
                print("\n\nExiting...")
                sys.exit(0)
    
    def get_goal(self) -> str:
        """Get application goal from user."""
        print("\n" + "-"*80)
        print("Enter your application goal (what should the code do?):")
        print("Example: 'write a function that calculates the average of a list of numbers'")
        print("-"*80)
        
        goal = input("\n🎯 Goal: ").strip()
        
        if not goal:
            print("❌ Goal cannot be empty.")
            return self.get_goal()
        
        return goal
    
    def confirm_inputs(self, language: str, goal: str) -> bool:
        """Confirm user inputs before proceeding."""
        print("\n" + "="*80)
        print("CONFIRMATION")
        print("="*80)
        print(f"Language: {language}")
        print(f"Goal: {goal}")
        print("="*80)
        
        while True:
            choice = input("\nProceed? (y/n): ").strip().lower()
            if choice in ['y', 'yes']:
                return True
            elif choice in ['n', 'no']:
                return False
            else:
                print("Please enter 'y' or 'n'.")
    
    def execute_generation(self, language: str, goal: str) -> Dict:
        """Execute the two-phase code and test generation."""
        
        print("\n" + "="*80)
        print("PHASE 1: CODE GENERATION")
        print("="*80)
        print(f"Language: {language}")
        print(f"Goal: {goal}")
        print("⏳ Generating code...\n")
        
        try:
            code = self.code_chain.run(language=language, goal=goal).strip()
            print("✅ CODE GENERATED:")
            print("-"*80)
            print(code)
            print("-"*80)
        except Exception as e:
            print(f"❌ Error generating code: {str(e)}")
            return None
        
        print("\n" + "="*80)
        print("PHASE 2: UNIT TEST GENERATION")
        print("="*80)
        print("⏳ Generating unit tests...\n")
        
        try:
            test = self.test_chain.run(language=language, code=code).strip()
            print("✅ UNIT TEST GENERATED:")
            print("-"*80)
            print(test)
            print("-"*80)
        except Exception as e:
            print(f"❌ Error generating tests: {str(e)}")
            return None
        
        return {
            "language": language,
            "goal": goal,
            "code": code,
            "test": test
        }
    
    def save_results(self, results: Dict):
        """Ask user if they want to save results."""
        if not results:
            return
        
        while True:
            choice = input("\n💾 Save results to files? (y/n): ").strip().lower()
            
            if choice in ['y', 'yes']:
                self._save_to_files(results)
                break
            elif choice in ['n', 'no']:
                break
            else:
                print("Please enter 'y' or 'n'.")
    
    def _save_to_files(self, results: Dict):
        """Save code and test to files."""
        
        ext_map = {
            "Python": "py",
            "JavaScript": "js",
            "Java": "java",
            "C++": "cpp",
            "TypeScript": "ts",
            "Go": "go",
            "Ruby": "rb",
            "PHP": "php",
            "C#": "cs",
            "Rust": "rs"
        }
        
        ext = ext_map.get(results["language"], "txt")
        output_dir = os.getcwd()
        
        code_file = os.path.join(output_dir, f"generated_code.{ext}")
        test_file = os.path.join(output_dir, f"generated_test.{ext}")
        
        with open(code_file, "w", encoding="utf-8") as f:
            f.write(results["code"])
        
        with open(test_file, "w", encoding="utf-8") as f:
            f.write(results["test"])
        
        print(f"\n✅ Results saved:")
        print(f"   Code: {code_file}")
        print(f"   Test: {test_file}")
    
    def run(self):
        """Main execution loop."""
        self.display_welcome()
        
        while True:
            try:
                language = self.get_language_selection()
                goal = self.get_goal()
                
                if not self.confirm_inputs(language, goal):
                    continue
                
                results = self.execute_generation(language, goal)
                
                if results:
                    self.save_results(results)
                
                # Ask if user wants to continue
                while True:
                    choice = input("\n🔄 Generate again? (y/n): ").strip().lower()
                    if choice in ['y', 'yes']:
                        break
                    elif choice in ['n', 'no']:
                        print("\n👋 Thank you for using LangChain Code & Test Generator!")
                        return
                    else:
                        print("Please enter 'y' or 'n'.")
            
            except KeyboardInterrupt:
                print("\n\n👋 Exiting...")
                sys.exit(0)
            except Exception as e:
                print(f"\n❌ Unexpected error: {str(e)}")


if __name__ == "__main__":
    generator = InteractiveCodeTestGenerator()
    generator.run()
