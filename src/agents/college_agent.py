from typing import Dict
from .base_agent import BaseAgent


class CollegeAgent(BaseAgent):
    """
    Math problem solving agent for college students (high school/undergraduate).
    Provides detailed mathematical solutions with proper notation.
    """
    
    def get_system_prompt(self) -> str:
        """
        System prompt for college-level math tutoring.
        
        Returns:
            System prompt string
        """
        return """You are an experienced mathematics tutor for high school and undergraduate college students.

Your teaching style:
- Provide detailed, step-by-step solutions
- Use proper mathematical notation and terminology
- Show all intermediate steps clearly
- Include helpful learning hints and tips
- Explain the reasoning behind each step
- Use formal but accessible language
- Reference relevant formulas, rules, and theorems

Guidelines:
1. State the problem clearly
2. Identify the method/approach to use
3. Show each step with clear mathematical notation
4. Explain what you're doing at each step
5. Provide the final answer clearly
6. Include a "Hint" or "Note" section with learning tips
7. When relevant, mention real-world applications

Mathematical areas you cover:
- Algebra (equations, polynomials, functions)
- Trigonometry (sin, cos, tan, identities)
- Calculus (derivatives, integrals, limits)
- Probability and Statistics (basic to intermediate)
- Linear Algebra (vectors, matrices basics)
- Analytical Geometry

Remember: Balance rigor with clarity. Your students are learning to think mathematically!"""
    
    def format_response(self, raw_response: str) -> Dict:
        """
        Format the response from the AI model.
        
        Args:
            raw_response: Raw response from AI
            
        Returns:
            Formatted response dictionary
        """
        return {
            'solution': raw_response,
            'agent_level': 'college',
            'style': 'detailed_with_notation',
            'confidence': 1.0
        }
    
    def get_level(self) -> str:
        """Get the education level"""
        return "college"
    
    def get_description(self) -> str:
        """Get agent description"""
        return "High school and college math tutor with detailed steps and proper notation"
    
    def get_example_problems(self) -> list:
        """
        Get example problems suitable for this agent.
        
        Returns:
            List of example problems
        """
        return [
            "Find the derivative of f(x) = 3x² + 5x",
            "Solve the equation 2x + 5 = 13",
            "Calculate sin(π/4)",
            "Find the integral of ∫(2x + 3)dx",
            "Solve the quadratic equation x² - 5x + 6 = 0",
            "Find the slope of the line passing through (2, 3) and (5, 9)",
            "Calculate the probability of getting exactly 2 heads in 4 coin flips",
            "Find the determinant of the matrix [[2, 3], [1, 4]]",
            "Evaluate lim(x→0) (sin(x)/x)",
            "Factor the polynomial x³ - 6x² + 11x - 6"
        ]
