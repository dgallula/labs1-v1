#!/usr/bin/env python
# coding: utf-8
import sys
sys.stdout.reconfigure(encoding='utf-8')

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def main():
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    
    language = "Python"
    goal = "write a function that calculates average"
    
    print("=" * 80)
    print("PHASE 1: CODE GENERATION")
    print("=" * 80)
    print("\nLanguage: Python")
    print("Goal: " + goal)
    print("\nGenerating code...\n")
    
    code_prompt = "Write Python code for: " + goal + "\n\nOutput only the code."
    
    code_response = llm.invoke(code_prompt)
    code_text = code_response.content
    
    print("CODE GENERATED:")
    print("-" * 80)
    print(code_text)
    print("-" * 80)
    
    print("\n" + "=" * 80)
    print("PHASE 2: UNIT TEST GENERATION")
    print("=" * 80)
    print("\nGenerating tests...\n")
    
    test_prompt = "Write Python unit tests for this code:\n" + code_text + "\n\nOutput only the test code."
    
    test_response = llm.invoke(test_prompt)
    test_text = test_response.content
    
    print("UNIT TESTS GENERATED:")
    print("-" * 80)
    print(test_text)
    print("-" * 80)
    
    with open("generated_code.py", "w", encoding="utf-8") as f:
        f.write(code_text)
    
    with open("generated_test.py", "w", encoding="utf-8") as f:
        f.write(test_text)
    
    print("\n" + "=" * 80)
    print("SUCCESS!")
    print("=" * 80)
    print("\nFiles saved:")
    print("  - generated_code.py")
    print("  - generated_test.py")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error: " + str(e))
        sys.exit(1)
