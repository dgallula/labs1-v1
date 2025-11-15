#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys

# Early monkey-patch for httpx encoding
def patch_httpx():
    import httpx._models
    original_init = httpx._models.Headers.__init__
    
    def patched_init(self, headers=None, **kwargs):
        # If headers is a dict, sanitize it
        if isinstance(headers, dict):
            sanitized = {}
            for k, v in headers.items():
                if isinstance(v, str):
                    try:
                        v.encode('ascii')
                    except UnicodeEncodeError:
                        v = v.encode('utf-8', errors='ignore').decode('utf-8')
                sanitized[k] = v
            headers = sanitized
        
        try:
            original_init(self, headers, **kwargs)
        except UnicodeEncodeError:
            # Fall back: skip problematic headers
            if isinstance(headers, dict):
                cleaned = {k: v for k, v in headers.items() if isinstance(v, str) and all(ord(c) < 128 for c in v)}
                original_init(self, cleaned, **kwargs)
            else:
                original_init(self, None, **kwargs)
    
    httpx._models.Headers.__init__ = patched_init

patch_httpx()

# Now set encoding and imports
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# Load .env file
load_dotenv()

# Get API key and strip quotes
api_key = os.getenv("OPENAI_API_KEY", "").strip()
if api_key.startswith('"') and api_key.endswith('"'):
    api_key = api_key[1:-1]

if not api_key:
    print("Error: OPENAI_API_KEY not found in environment")
    sys.exit(1)

print(f"API Key loaded: {api_key[:20]}...")

# Initialize LLM
try:
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0.7,
        api_key=api_key,
        timeout=30.0
    )
except Exception as e:
    print(f"Error initializing LLM: {e}")
    sys.exit(1)

# Define prompts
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
print("Calling OpenAI API...")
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

print("\nSUCCESS: Code generation and testing complete")
print("Code saved to: generated_code.py")
print("Tests saved to: generated_tests.py")
