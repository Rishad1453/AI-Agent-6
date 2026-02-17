import argparse
import sys
from typing import Optional, Dict
from dotenv import load_dotenv

from .routing import Router
from .utils import ResponseFormatter

load_dotenv()


class MathProblemSolver:
    """
    Main class for the multi-agent math problem solving system.
    """
    
    def __init__(self, model_provider: str = None, model_name: str = None):
        """
        Initialize the solver system.
        
        Args:
            model_provider: AI model provider
            model_name: Specific model name
        """
        self.router = Router(model_provider, model_name)
        self.formatter = ResponseFormatter()
    
    def solve(self, problem: str, level: Optional[str] = None, 
              show_routing: bool = False, show_metadata: bool = True) -> str:
        """
        Solve a math problem.
        
        Args:
            problem: The math problem to solve
            level: Optional explicit level (school, college, university)
            show_routing: Whether to show routing information
            show_metadata: Whether to show solution metadata
            
        Returns:
            Formatted solution string
        """
        try:
            # Get routing info if requested
            if show_routing and not level:
                routing_info = self.router.get_routing_info(problem)
                print(self.formatter.format_routing_info(routing_info))
                print()
            
            # Route to appropriate agent
            agent, confidence, detected_level = self.router.route(problem, level)
            
            # Solve the problem
            result = agent.solve(problem)
            result['confidence'] = confidence
            
            # Format and return
            return self.formatter.format_solution(result, show_metadata)
            
        except Exception as e:
            return self.formatter.format_error(str(e), problem)
    
    def solve_with_all_agents(self, problem: str) -> str:
        """
        Solve a problem with all three agents for comparison.
        
        Args:
            problem: The math problem to solve
            
        Returns:
            Formatted comparison string
        """
        results = {}
        
        for level in ['school', 'college', 'university']:
            try:
                agent, _, _ = self.router.route(problem, level)
                result = agent.solve(problem)
                results[level] = result
            except Exception as e:
                results[level] = {'error': str(e)}
        
        return self.formatter.format_comparison(results)
    
    def get_agent_info(self, level: str) -> str:
        """
        Get information about a specific agent.
        
        Args:
            level: Agent level (school, college, university)
            
        Returns:
            Formatted agent info
        """
        try:
            agent, _, _ = self.router.route("", level)
            info = agent.get_agent_info()
            return self.formatter.format_agent_info(info)
        except Exception as e:
            return self.formatter.format_error(str(e))
    
    def interactive_mode(self):
        """
        Run in interactive mode.
        """
        print("=" * 70)
        print("Multi-Agent Math Problem Solving System")
        print("=" * 70)
        print()
        print("Available commands:")
        print("  solve <problem> [--level <level>]  - Solve a problem")
        print("  compare <problem>                  - Compare all agents")
        print("  info <level>                       - Get agent info")
        print("  help                               - Show this help")
        print("  quit                               - Exit")
        print()
        print("Levels: school, college, university")
        print("=" * 70)
        print()
        
        while True:
            try:
                user_input = input("\n> ").strip()
                
                if not user_input:
                    continue
                
                parts = user_input.split()
                command = parts[0].lower()
                
                if command == 'quit' or command == 'exit':
                    print("Goodbye!")
                    break
                
                elif command == 'help':
                    print("Commands:")
                    print("  solve <problem> [--level <level>]")
                    print("  compare <problem>")
                    print("  info <level>")
                    print("  quit")
                
                elif command == 'solve':
                    if len(parts) < 2:
                        print("Usage: solve <problem> [--level <level>]")
                        continue
                    
                    # Parse problem and level
                    level = None
                    if '--level' in parts:
                        level_idx = parts.index('--level')
                        if level_idx + 1 < len(parts):
                            level = parts[level_idx + 1]
                            problem = ' '.join(parts[1:level_idx])
                        else:
                            print("Error: --level requires a value")
                            continue
                    else:
                        problem = ' '.join(parts[1:])
                    
                    print()
                    result = self.solve(problem, level, show_routing=True)
                    print(result)
                
                elif command == 'compare':
                    if len(parts) < 2:
                        print("Usage: compare <problem>")
                        continue
                    
                    problem = ' '.join(parts[1:])
                    print()
                    result = self.solve_with_all_agents(problem)
                    print(result)
                
                elif command == 'info':
                    if len(parts) < 2:
                        print("Usage: info <level>")
                        continue
                    
                    level = parts[1]
                    print()
                    info = self.get_agent_info(level)
                    print(info)
                
                else:
                    # Treat as direct problem input
                    print()
                    result = self.solve(user_input, show_routing=True)
                    print(result)
                
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")


def main():
    """
    Command-line interface for the solver.
    """
    parser = argparse.ArgumentParser(
        description='Multi-Agent Math Problem Solving System'
    )
    
    parser.add_argument(
        '--problem', '-p',
        type=str,
        help='Math problem to solve'
    )
    
    parser.add_argument(
        '--level', '-l',
        type=str,
        choices=['school', 'college', 'university'],
        help='Education level (auto-detected if not specified)'
    )
    
    parser.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Run in interactive mode'
    )
    
    parser.add_argument(
        '--compare', '-c',
        action='store_true',
        help='Compare solutions from all agents'
    )
    
    parser.add_argument(
        '--show-routing', '-r',
        action='store_true',
        help='Show routing analysis'
    )
    
    parser.add_argument(
        '--model-provider',
        type=str,
        choices=['openai', 'anthropic'],
        help='AI model provider'
    )
    
    parser.add_argument(
        '--model-name',
        type=str,
        help='Specific model name'
    )
    
    args = parser.parse_args()
    
    # Initialize solver
    solver = MathProblemSolver(args.model_provider, args.model_name)
    
    # Interactive mode
    if args.interactive:
        solver.interactive_mode()
        return
    
    # Solve a problem
    if args.problem:
        if args.compare:
            result = solver.solve_with_all_agents(args.problem)
        else:
            result = solver.solve(
                args.problem, 
                args.level, 
                show_routing=args.show_routing
            )
        print(result)
        return
    
    # No arguments - show help
    parser.print_help()


if __name__ == '__main__':
    main()
