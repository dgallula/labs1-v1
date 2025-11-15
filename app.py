#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
LangChain Code & Test Generator - Simplified Version
Phase 1: Generate code from goal
Phase 2: Generate tests from code
"""

import sys
import os
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8')
load_dotenv()

try:
    from langchain_openai import ChatOpenAI
except ImportError:
    print("ERROR: langchain_openai not installed")
    print("Install: pip install langchain-openai")
    sys.exit(1)

def generate_code(goal, language="Python"):
    """Phase 1: Generate code"""
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    prompt = f"Write {language} code for: {goal}\n\nOutput ONLY the code."
    response = llm.invoke(prompt)
    return response.content

def generate_tests(code, language="Python"):
    """Phase 2: Generate tests"""
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    prompt = f"Write {language} unit tests for this code:\n{code}\n\nOutput ONLY the test code."
    response = llm.invoke(prompt)
    return response.content

def main():
    """Main execution"""
    print("\n" + "="*80)
    print("LANGCHAIN CODE & TEST GENERATOR")
    print("="*80)
    
    goal = "write a function that calculates the average of a list of numbers"
    language = "Python"
    
    # Phase 1
    print("\nPHASE 1: CODE GENERATION")
    print("-"*80)
    print(f"Language: {language}")
    print(f"Goal: {goal}\n")
    print("Generating code...")
    
    code = generate_code(goal, language)
    print("\nGENERATED CODE:")
    print(code)
    
    # Phase 2
    print("\n" + "="*80)
    print("PHASE 2: TEST GENERATION")
    print("-"*80)
    print("Generating tests...")
    
    tests = generate_tests(code, language)
    print("\nGENERATED TESTS:")
    print(tests)
    
    # Save files
    print("\n" + "="*80)
    print("SAVING FILES...")
    print("-"*80)
    
    with open("generated_code.py", "w", encoding="utf-8") as f:
        f.write(code)
    print("OK: generated_code.py")
    
    with open("generated_test.py", "w", encoding="utf-8") as f:
        f.write(tests)
    print("OK: generated_test.py")
    
    print("\n" + "="*80)
    print("SUCCESS!")
    print("="*80)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
