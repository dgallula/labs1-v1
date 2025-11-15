import sys
import os
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8')
load_dotenv()

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model='gpt-3.5-turbo', temperature=0.7)

print('='*80)
print('LANGCHAIN CODE & TEST GENERATOR')
print('='*80)
print()
print('PHASE 1: CODE GENERATION')
print('-'*80)

goal = 'Calculate average of numbers'
lang = 'Python'

print('Language: ' + lang)
print('Goal: ' + goal)
print('Generating code...')
print()

prompt1 = 'Write ' + lang + ' code: ' + goal + '. Return only code.'
code = llm.invoke(prompt1).content

print('GENERATED CODE:')
print('-'*80)
print(code)
print('-'*80)

with open('generated_code.py', 'w', encoding='utf-8') as f:
    f.write(code)
print('[SAVED: generated_code.py]')

print()
print('PHASE 2: TEST GENERATION')
print('-'*80)
print('Generating tests...')
print()

prompt2 = 'Write ' + lang + ' unit tests:\n' + code + '\n\nReturn only tests.'
tests = llm.invoke(prompt2).content

print('GENERATED TESTS:')
print('-'*80)
print(tests)
print('-'*80)

with open('generated_test.py', 'w', encoding='utf-8') as f:
    f.write(tests)
print('[SAVED: generated_test.py]')

print()
print('='*80)
print('SUCCESS!')
print('='*80)
