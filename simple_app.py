#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
LangChain Code & Test Generator - Ultra Simplified
Phase 1: Generate code from goal
Phase 2: Generate tests from code
"""

import sys
import os
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8')
load_dotenv()

from langchain_openai import ChatOpenAI

def main():
    print("\n" + "="*80)
    print("LANGCHAIN CODE & TEST GENERATOR")
    print("="*80)
    
    # Initialize LLM
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    
    # Phase 1: Generate Code
    print("\nPHASE 1: CODE GENERATION")
    print("-"*80)
    
    goal = "Calculate the average of a list of numbers"
    language = "Python"
    
    print(f"Language: {language}")
    print(f"Goal: {goal}\n")
    print("Generating code...\n")
    
    code_prompt = f"Write {language} code that: {goal}. Return only the code."
    code_response = llm.invoke(code_prompt)
    generated_code = code_response.content
    
    print("GENERATED CODE:")
    print("-"*80)
    print(generated_code)
    print("-"*80)
    
    # Save code
    with open("generated_code.py", "w", encoding="utf-8") as f:
        f.write(generated_code)
    print("\n[SAVED: generated_code.py]")
    
    # Phase 2: Generate Tests
    print("\nPHASE 2: TEST GENERATION")
    print("-"*80)
    print("Generating tests...\n")
    
    test_prompt = f"Write {language} unit tests for this code:\n{generated_code}\n\nReturn only the test code."
    test_response = llm.invoke(test_prompt)
    generated_tests = test_response.content
    
    print("GENERATED TESTS:")
    print("-"*80)
    print(generated_tests)
    print("-"*80)
    
    # Save tests
    with open("generated_test.py", "w", encoding="utf-8") as f:
        f.write(generated_tests)
    print("\n[SAVED: generated_test.py]")
    
    print("\n" + "="*80)
    print("SUCCESS: Two-phase generation complete!")
    print("="*80 + "\n")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
