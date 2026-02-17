import sys
import os
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.main import MathProblemSolver
from src.routing import Router
from src.utils import ResponseFormatter


def load_test_cases():
    """Load test cases from JSON file"""
    test_file = os.path.join(os.path.dirname(__file__), '..', 'tests', 'test_cases.json')
    with open(test_file, 'r') as f:
        return json.load(f)


def demonstrate_routing():
    """Demonstrate the routing system"""
    print("\n" + "=" * 70)
    print("DEMONSTRATION 1: ROUTING SYSTEM")
    print("=" * 70)
    
    router = Router()
    formatter = ResponseFormatter()
    
    demo_problems = [
        "What is 12 × 8?",
        "Find the derivative of 3x²",
        "Solve the differential equation dy/dx + y = e^x"
    ]
    
    for problem in demo_problems:
        print(f"\nProblem: {problem}")
        routing_info = router.get_routing_info(problem)
        print(formatter.format_routing_info(routing_info))


def demonstrate_school_agent():
    """Demonstrate School Agent"""
    print("\n" + "=" * 70)
    print("DEMONSTRATION 2: SCHOOL AGENT (LEVEL 1)")
    print("=" * 70)
    
    solver = MathProblemSolver()
    test_cases = load_test_cases()
    
    # School problems
    problems = test_cases['school_problems'][:3]  # First 3 problems
    
    for idx, problem_data in enumerate(problems, 1):
        print(f"\n--- School Problem {idx} ---")
        print(f"Problem: {problem_data['problem']}")
        print(f"Category: {problem_data['category']}")
        print(f"Expected Answer: {problem_data['expected_answer']}")
        print("\nAgent Response:")
        print("-" * 70)
        
        result = solver.solve(
            problem_data['problem'],
            level='school',
            show_metadata=False
        )
        print(result)


def demonstrate_college_agent():
    """Demonstrate College Agent"""
    print("\n" + "=" * 70)
    print("DEMONSTRATION 3: COLLEGE AGENT (LEVEL 2)")
    print("=" * 70)
    
    solver = MathProblemSolver()
    test_cases = load_test_cases()
    
    # College problems
    problems = test_cases['college_problems'][:3]  # First 3 problems
    
    for idx, problem_data in enumerate(problems, 1):
        print(f"\n--- College Problem {idx} ---")
        print(f"Problem: {problem_data['problem']}")
        print(f"Category: {problem_data['category']}")
        print(f"Expected Answer: {problem_data['expected_answer']}")
        print("\nAgent Response:")
        print("-" * 70)
        
        result = solver.solve(
            problem_data['problem'],
            level='college',
            show_metadata=False
        )
        print(result)


def demonstrate_university_agent():
    """Demonstrate University Agent"""
    print("\n" + "=" * 70)
    print("DEMONSTRATION 4: UNIVERSITY AGENT (LEVEL 3)")
    print("=" * 70)
    
    solver = MathProblemSolver()
    test_cases = load_test_cases()
    
    # University problems
    problems = test_cases['university_problems'][:3]  # First 3 problems
    
    for idx, problem_data in enumerate(problems, 1):
        print(f"\n--- University Problem {idx} ---")
        print(f"Problem: {problem_data['problem']}")
        print(f"Category: {problem_data['category']}")
        print(f"Expected Answer: {problem_data['expected_answer']}")
        print("\nAgent Response:")
        print("-" * 70)
        
        result = solver.solve(
            problem_data['problem'],
            level='university',
            show_metadata=False
        )
        print(result)


def demonstrate_comparison():
    """Demonstrate all agents solving the same problem"""
    print("\n" + "=" * 70)
    print("DEMONSTRATION 5: AGENT COMPARISON")
    print("=" * 70)
    print("\nShowing how all three agents handle the same problem:\n")
    
    solver = MathProblemSolver()
    
    # Use a problem that's ambiguous enough for all levels
    problem = "What is 20 + 15?"
    
    print(f"Problem: {problem}\n")
    result = solver.solve_with_all_agents(problem)
    print(result)


def demonstrate_auto_detection():
    """Demonstrate automatic level detection"""
    print("\n" + "=" * 70)
    print("DEMONSTRATION 6: AUTOMATIC LEVEL DETECTION")
    print("=" * 70)
    
    router = Router()
    formatter = ResponseFormatter()
    
    test_problems = [
        ("What is 5 + 3?", "should detect as SCHOOL"),
        ("Solve for x: 2x + 3 = 7", "should detect as COLLEGE"),
        ("Prove that the eigenvalues of a symmetric matrix are real", "should detect as UNIVERSITY")
    ]
    
    for problem, expectation in test_problems:
        print(f"\nProblem: {problem}")
        print(f"Expectation: {expectation}")
        
        routing_info = router.get_routing_info(problem)
        detected_level = routing_info['detected_level']
        confidence = routing_info['confidence'] * 100
        
        print(f"Detected Level: {detected_level.upper()}")
        print(f"Confidence: {confidence:.1f}%")


def demonstrate_agent_info():
    """Show information about each agent"""
    print("\n" + "=" * 70)
    print("DEMONSTRATION 7: AGENT INFORMATION")
    print("=" * 70)
    
    solver = MathProblemSolver()
    formatter = ResponseFormatter()
    
    for level in ['school', 'college', 'university']:
        print(f"\n{level.upper()} AGENT:")
        print("-" * 70)
        info = solver.get_agent_info(level)
        print(info)


def main():
    """Run all demonstrations"""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + "MULTI-AGENT MATH PROBLEM SOLVING SYSTEM - DEMONSTRATION".center(68) + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "=" * 68 + "╝")
    
    try:
        # Check if API keys are configured
        import os
        from dotenv import load_dotenv
        load_dotenv()
        
        if not os.getenv('OPENAI_API_KEY') and not os.getenv('ANTHROPIC_API_KEY'):
            print("\n⚠️  WARNING: No API keys found in environment variables!")
            print("To use the system, please:")
            print("1. Copy .env.example to .env")
            print("2. Add your API key (OPENAI_API_KEY or ANTHROPIC_API_KEY)")
            print("\nThe routing and structure demonstrations will still work:")
        
        # Run demonstrations
        demonstrate_routing()
        demonstrate_agent_info()
        
        # Try to run agent demonstrations if API is available
        if os.getenv('OPENAI_API_KEY') or os.getenv('ANTHROPIC_API_KEY'):
            print("\n🔄 Running agent demonstrations with API...\n")
            
            # Uncomment these when API is configured:
            # demonstrate_school_agent()
            # demonstrate_college_agent()
            # demonstrate_university_agent()
            # demonstrate_comparison()
            # demonstrate_auto_detection()
            
            print("Note: To see full agent responses, uncomment the demonstration functions in demo.py")
        
        print("\n" + "=" * 70)
        print("DEMONSTRATION COMPLETE")
        print("=" * 70)
        print("\nNext steps:")
        print("1. Configure your API keys in .env")
        print("2. Run: python examples/demo.py")
        print("3. Try interactive mode: python -m src.main --interactive")
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during demonstration: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
