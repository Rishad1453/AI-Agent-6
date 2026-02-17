from typing import Any, Optional
import re


class MathSolver:
    """
    Utility class for mathematical operations and validation.
    Can be extended to use SymPy for symbolic mathematics.
    """
    
    @staticmethod
    def evaluate_expression(expression: str) -> Optional[float]:
        """
        Safely evaluate a mathematical expression.
        
        Args:
            expression: Mathematical expression as string
            
        Returns:
            Result as float, or None if invalid
        """
        try:
            # Remove whitespace
            expression = expression.strip()
            
            # Replace common symbols
            expression = expression.replace('×', '*')
            expression = expression.replace('÷', '/')
            expression = expression.replace('^', '**')
            
            # Only allow safe characters
            if not re.match(r'^[0-9+\-*/().\s]+$', expression):
                return None
            
            # Evaluate
            result = eval(expression)
            return float(result)
        except:
            return None
    
    @staticmethod
    def validate_numeric_result(result: Any, expected: float, tolerance: float = 1e-6) -> bool:
        """
        Validate a numeric result against expected value.
        
        Args:
            result: Result to validate
            expected: Expected value
            tolerance: Acceptable tolerance
            
        Returns:
            True if valid, False otherwise
        """
        try:
            result_float = float(result)
            return abs(result_float - expected) < tolerance
        except:
            return False
    
    @staticmethod
    def extract_numbers(text: str) -> list:
        """
        Extract all numbers from text.
        
        Args:
            text: Text to extract from
            
        Returns:
            List of numbers
        """
        # Find integers and decimals
        numbers = re.findall(r'-?\d+\.?\d*', text)
        return [float(n) for n in numbers if n]
    
    @staticmethod
    def extract_answer(solution_text: str) -> Optional[str]:
        """
        Extract the final answer from solution text.
        
        Args:
            solution_text: Solution text
            
        Returns:
            Extracted answer or None
        """
        # Look for common answer patterns
        patterns = [
            r'[Aa]nswer[:\s]+(.+?)(?:\n|$)',
            r'[Ff]inal [Aa]nswer[:\s]+(.+?)(?:\n|$)',
            r'[Ss]olution[:\s]+(.+?)(?:\n|$)',
            r'=\s*(.+?)(?:\n|$)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, solution_text)
            if match:
                return match.group(1).strip()
        
        return None
    
    @staticmethod
    def is_equation(text: str) -> bool:
        """
        Check if text contains an equation.
        
        Args:
            text: Text to check
            
        Returns:
            True if contains equation
        """
        # Look for equals sign with mathematical expressions on both sides
        return bool(re.search(r'\w+\s*=\s*\w+', text))
    
    @staticmethod
    def format_number(number: float, decimals: int = 2) -> str:
        """
        Format a number for display.
        
        Args:
            number: Number to format
            decimals: Number of decimal places
            
        Returns:
            Formatted string
        """
        if number == int(number):
            return str(int(number))
        return f"{number:.{decimals}f}".rstrip('0').rstrip('.')
    
    @staticmethod
    def simplify_with_sympy(expression: str) -> Optional[str]:
        """
        Simplify an expression using SymPy (if available).
        
        Args:
            expression: Mathematical expression
            
        Returns:
            Simplified expression or None
        """
        try:
            import sympy as sp
            # Parse and simplify
            expr = sp.sympify(expression)
            simplified = sp.simplify(expr)
            return str(simplified)
        except ImportError:
            # SymPy not installed
            return None
        except:
            # Failed to parse/simplify
            return None
    
    @staticmethod
    def solve_equation_with_sympy(equation: str, variable: str = 'x') -> Optional[list]:
        """
        Solve an equation using SymPy (if available).
        
        Args:
            equation: Equation to solve
            variable: Variable to solve for
            
        Returns:
            List of solutions or None
        """
        try:
            import sympy as sp
            x = sp.Symbol(variable)
            
            # Parse equation (assumes form "expr1 = expr2")
            if '=' in equation:
                left, right = equation.split('=')
                expr = sp.sympify(left) - sp.sympify(right)
            else:
                expr = sp.sympify(equation)
            
            # Solve
            solutions = sp.solve(expr, x)
            return [str(sol) for sol in solutions]
        except ImportError:
            return None
        except:
            return None
    
    @staticmethod
    def differentiate_with_sympy(expression: str, variable: str = 'x') -> Optional[str]:
        """
        Differentiate an expression using SymPy (if available).
        
        Args:
            expression: Expression to differentiate
            variable: Variable to differentiate with respect to
            
        Returns:
            Derivative as string or None
        """
        try:
            import sympy as sp
            x = sp.Symbol(variable)
            expr = sp.sympify(expression)
            derivative = sp.diff(expr, x)
            return str(derivative)
        except ImportError:
            return None
        except:
            return None
    
    @staticmethod
    def integrate_with_sympy(expression: str, variable: str = 'x') -> Optional[str]:
        """
        Integrate an expression using SymPy (if available).
        
        Args:
            expression: Expression to integrate
            variable: Variable to integrate with respect to
            
        Returns:
            Integral as string or None
        """
        try:
            import sympy as sp
            x = sp.Symbol(variable)
            expr = sp.sympify(expression)
            integral = sp.integrate(expr, x)
            return str(integral)
        except ImportError:
            return None
        except:
            return None
