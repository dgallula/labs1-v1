"""
Demo Script: LangChain Code & Test Generator

This script demonstrates the two-phase code and test generation process
with multiple examples in different programming languages.

Usage:
    python demo_examples.py
"""

from advanced_code_test_generator import CodeTestGeneratorChain


def demo_example(
    language: str,
    goal: str,
    chain: CodeTestGeneratorChain
):
    """
    Execute a demo example and display results.
    
    Args:
        language (str): Programming language
        goal (str): Application goal
        chain (CodeTestGeneratorChain): The generator chain
    """
    print(f"\n{'='*80}")
    print(f"📌 EXAMPLE: {goal}")
    print('='*80)
    
    try:
        results = chain.run(language=language, goal=goal)
        return True
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False


def main():
    """Run demo examples."""
    
    print("\n" + "="*80)
    print("🎬 LANGCHAIN CODE & TEST GENERATOR - DEMO")
    print("="*80)
    print("\nThis demo showcases the two-phase generation system with various")
    print("programming languages and application goals.\n")
    
    # Initialize chain
    chain = CodeTestGeneratorChain(
        model="gpt-3.5-turbo",
        temperature=0.7
    )
    
    # Define demo examples
    examples = [
        {
            "language": "Python",
            "goal": "write a function that calculates the sum of all numbers in a list"
        },
        {
            "language": "JavaScript",
            "goal": "write a function that checks if a string is a palindrome"
        },
        {
            "language": "Python",
            "goal": "write a class that implements a simple stack with push and pop methods"
        },
    ]
    
    # Run examples
    successful = 0
    for example in examples:
        if demo_example(
            language=example["language"],
            goal=example["goal"],
            chain=chain
        ):
            successful += 1
    
    # Summary
    print(f"\n{'='*80}")
    print(f"✨ DEMO COMPLETED: {successful}/{len(examples)} examples executed successfully")
    print('='*80)


if __name__ == "__main__":
    main()
