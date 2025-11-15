#!/usr/bin/env python
# coding: utf-8
"""LangChain Two-Phase Code and Test Generation"""

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import sys
import io

# Force UTF-8
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

load_dotenv()

code_prompt = PromptTemplate(
    input_variables=["language", "goal"],
    template="You are an expert software engineer. Write {language} code that achieves this goal: {goal}\n\nOutput only the code in {language}."
)

test_prompt = PromptTemplate(
    input_variables=["language", "code"],
    template="You are a QA engineer. Write unit tests for this {language} code:\n{code}\n\nOutput only the test code."
)

def main():
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
    
    language = "Python"
    goal = "write a function that calculates the average of a list of numbers"
    
    code_chain = code_prompt | llm
    test_chain = test_prompt | llm
    
    print("=" * 80)
    print("PHASE 1: CODE GENERATION")
    print("=" * 80)
    print("\nLanguage: " + language)
    print("Goal: " + goal)
    print("\nGenerating code...\n")
    
    code_response = code_chain.invoke({"language": language, "goal": goal})
    code_text = code_response.content.encode('ascii', errors='replace').decode('ascii')
    
    print("CODE GENERATED:")
    print("-" * 80)
    print(code_text)
    print("-" * 80)
    
    print("\n" + "=" * 80)
    print("PHASE 2: UNIT TEST GENERATION")
    print("=" * 80)
    print("\nGenerating tests...\n")
    
    test_response = test_chain.invoke({"language": language, "code": code_text})
    test_text = test_response.content.encode('ascii', errors='replace').decode('ascii')
    
    print("UNIT TESTS GENERATED:")
    print("-" * 80)
    print(test_text)
    print("-" * 80)
    
    with open("generated_code.py", "w") as f:
        f.write(code_text)
    
    with open("generated_test.py", "w") as f:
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
