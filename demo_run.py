"""
Demo Run - LangChain Code & Test Generator
Version de démonstration sans clé API OpenAI requise
"""

from langchain_core.prompts import PromptTemplate
from typing import Dict
import json

# ============================================================================
# DEMO: Simulated Output
# ============================================================================

def demo_code_generation():
    """Simulated Phase 1: Code Generation"""
    
    demo_code = '''def calculate_average(numbers):
    """
    Calculate the average (mean) of a list of numbers.
    
    Args:
        numbers: A list of numeric values
    
    Returns:
        The average of the numbers, or 0 if the list is empty
    """
    if not numbers:
        return 0
    
    return sum(numbers) / len(numbers)
'''
    return demo_code


def demo_test_generation():
    """Simulated Phase 2: Test Generation"""
    
    demo_test = '''import unittest

class TestCalculateAverage(unittest.TestCase):
    def test_normal_list(self):
        """Test with a normal list of numbers."""
        result = calculate_average([1, 2, 3, 4, 5])
        self.assertEqual(result, 3.0)
    
    def test_single_number(self):
        """Test with a single number."""
        result = calculate_average([42])
        self.assertEqual(result, 42)
    
    def test_empty_list(self):
        """Test with an empty list (edge case)."""
        result = calculate_average([])
        self.assertEqual(result, 0)
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        result = calculate_average([-2, -1, 0, 1, 2])
        self.assertEqual(result, 0.0)
    
    def test_decimal_numbers(self):
        """Test with decimal numbers."""
        result = calculate_average([1.5, 2.5, 3.0])
        self.assertAlmostEqual(result, 2.333, places=2)


if __name__ == "__main__":
    unittest.main()
'''
    return demo_test


def run_demo():
    """Run the demonstration"""
    
    language = "Python"
    goal = "write a function that calculates the average of a list of numbers"
    
    print("\n" + "="*80)
    print("🚀 LANGCHAIN CODE & TEST GENERATOR - DEMONSTRATION")
    print("="*80)
    
    print(f"\n📝 Language: {language}")
    print(f"🎯 Goal: {goal}")
    
    # ========================================================================
    # PHASE 1: Code Generation
    # ========================================================================
    
    print("\n" + "="*80)
    print("PHASE 1: CODE GENERATION")
    print("="*80)
    print("⏳ Generating code...\n")
    
    code_output = demo_code_generation()
    
    print("✅ CODE GENERATED:")
    print("-"*80)
    print(code_output)
    print("-"*80)
    
    # ========================================================================
    # PHASE 2: Test Generation
    # ========================================================================
    
    print("\n" + "="*80)
    print("PHASE 2: UNIT TEST GENERATION")
    print("="*80)
    print("⏳ Generating unit tests...\n")
    
    test_output = demo_test_generation()
    
    print("✅ UNIT TEST GENERATED:")
    print("-"*80)
    print(test_output)
    print("-"*80)
    
    # ========================================================================
    # SAVE RESULTS
    # ========================================================================
    
    # Save code
    with open("generated_code.py", "w", encoding="utf-8") as f:
        f.write(code_output)
    
    # Save test
    with open("generated_test.py", "w", encoding="utf-8") as f:
        f.write(test_output)
    
    # Save metadata
    metadata = {
        "language": language,
        "goal": goal,
        "demo": True,
        "files": {
            "code": "generated_code.py",
            "test": "generated_test.py"
        }
    }
    
    with open("metadata.json", "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)
    
    print("\n" + "="*80)
    print("✨ DEMONSTRATION COMPLETED")
    print("="*80)
    print("\n💾 Files saved:")
    print("   ✓ generated_code.py")
    print("   ✓ generated_test.py")
    print("   ✓ metadata.json")
    
    print("\n" + "="*80)
    print("📌 NEXT STEPS")
    print("="*80)
    print("""
Pour utiliser le système avec l'API OpenAI réelle:

1. Obtenez une clé API:
   - Visitez: https://platform.openai.com/api-keys
   - Créez une nouvelle clé secrète

2. Définissez la variable d'environnement:
   $env:OPENAI_API_KEY = "votre-clé-api"

3. Lancez l'interface interactive:
   python interactive_generator.py

4. Ou utilisez la version avancée:
   python advanced_code_test_generator.py
""")
    
    print("="*80)


if __name__ == "__main__":
    run_demo()
