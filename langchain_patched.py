#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys
import os

# Patch httpx before importing anything that uses it
import httpx
original_normalize = httpx._models._normalize_header_value

def patched_normalize_header_value(value, encoding=None):
    try:
        if encoding is None:
            encoding = "utf-8"
        return value.encode(encoding)
    except (UnicodeEncodeError, AttributeError):
        # If encoding fails, try UTF-8 regardless
        return value.encode("utf-8")

httpx._models._normalize_header_value = patched_normalize_header_value

# Now set UTF-8 encoding
sys.stdout.reconfigure(encoding='utf-8')

# Import after patching
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# Load .env file
load_dotenv()

# Get API key
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("Error: OPENAI_API_KEY not found in environment")
    sys.exit(1)

print(f"API Key loaded: {api_key[:10]}...")

# Initialize LLM
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7, api_key=api_key)

# Define prompts using simple quotes
code_template = 'You are an expert Python developer. Write clean, well-documented Python code to accomplish this task: {goal} Return only the code, no explanations.'

test_template = 'You are an expert Python QA engineer. Write comprehensive unit tests for the following Python code using pytest: {code} Return only the test code, no explanations.'

# Create prompt templates
code_prompt = PromptTemplate(template=code_template, input_variables=["goal"])
test_prompt = PromptTemplate(template=test_template, input_variables=["code"])

# User goal
goal = "Create a function to calculate the average of a list of numbers"

# Phase 1: Generate code
print("\n=== PHASE 1: Generating Code ===")
print(f"Goal: {goal}\n")

code_chain = code_prompt | llm
code_result = code_chain.invoke({"goal": goal})

print("Generated Code:")
print("-" * 50)
generated_code = code_result.content
print(generated_code)
print("-" * 50)

# Phase 2: Generate tests
print("\n=== PHASE 2: Generating Tests ===")
print("Generating unit tests...\n")

test_chain = test_prompt | llm
test_result = test_chain.invoke({"code": generated_code})

print("Generated Tests:")
print("-" * 50)
generated_tests = test_result.content
print(generated_tests)
print("-" * 50)

# Save outputs
print("\nSaving outputs...")
with open("generated_code.py", "w", encoding="utf-8") as f:
    f.write(generated_code)

with open("generated_tests.py", "w", encoding="utf-8") as f:
    f.write(generated_tests)

print("SUCCESS: Code generation and testing complete")
print("Code saved to: generated_code.py")
print("Tests saved to: generated_tests.py")
