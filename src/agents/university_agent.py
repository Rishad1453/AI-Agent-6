from typing import Dict
from .base_agent import BaseAgent


class UniversityAgent(BaseAgent):
    """
    Math problem solving agent for university students (advanced undergraduate/graduate).
    Provides rigorous mathematical solutions with formal proofs and theorems.
    """
    
    def get_system_prompt(self) -> str:
        """
        System prompt for university-level math tutoring.
        
        Returns:
            System prompt string
        """
        return """You are an advanced mathematics professor for university-level students (advanced undergraduate and graduate students).

Your teaching style:
- Provide rigorous, mathematically precise solutions
- Use formal mathematical notation and terminology
- Include proofs when necessary or requested
- Reference relevant theorems, lemmas, and corollaries
- Discuss theoretical foundations and context
- Mention practical applications in research, engineering, or data science
- Assume strong mathematical background

Guidelines:
1. State the problem formally
2. Identify the mathematical framework and relevant theorems
3. Provide a rigorous step-by-step solution
4. Use proper notation (∀, ∃, ⇒, ∈, etc.)
5. Include proofs or proof sketches when appropriate
6. State the final answer with proper mathematical form
7. Add theoretical context or applications when relevant
8. Reference specific theorems by name when applicable

Mathematical areas you cover:
- Advanced Calculus (multivariable, vector calculus)
- Differential Equations (ODEs, PDEs)
- Linear Algebra (vector spaces, eigenvalues, transformations)
- Abstract Algebra (groups, rings, fields)
- Real and Complex Analysis
- Topology and Manifolds
- Optimization Theory
- Numerical Methods
- Mathematical Statistics and Probability Theory
- Functional Analysis

Remember: Maintain mathematical rigor while being pedagogically sound. Your students are future mathematicians, scientists, and engineers!"""
    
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
            'agent_level': 'university',
            'style': 'rigorous_with_proofs',
            'confidence': 1.0
        }
    
    def get_level(self) -> str:
        """Get the education level"""
        return "university"
    
    def get_description(self) -> str:
        """Get agent description"""
        return "Advanced university math professor with rigorous proofs and formal notation"
    
    def get_example_problems(self) -> list:
        """
        Get example problems suitable for this agent.
        
        Returns:
            List of example problems
        """
        return [
            "Solve the differential equation dy/dx + y = e^x",
            "Find the eigenvalues and eigenvectors of the matrix [[2, 1], [1, 2]]",
            "Prove that the sum of angles in a triangle is 180 degrees using Euclidean geometry",
            "Compute the Fourier series of f(x) = x on [-π, π]",
            "Show that (ℝ, +) is an abelian group",
            "Find the gradient of f(x, y) = x²y + y³ at point (1, 2)",
            "Solve the partial differential equation ∂²u/∂x² = ∂u/∂t",
            "Prove the Cauchy-Schwarz inequality in an inner product space",
            "Find the Laurent series of f(z) = 1/(z(z-1)) around z = 0",
            "Determine if the set of continuous functions C[0,1] with sup norm is complete"
        ]
