import re
from typing import Dict, Optional
from ..agents import SchoolAgent, CollegeAgent, UniversityAgent


class Router:
    """
    Routes math problems to the appropriate agent based on:
    1. Explicit level specification
    2. Keyword analysis
    3. Complexity scoring
    4. Domain classification
    """
    
    # Keywords for each level
    SCHOOL_KEYWORDS = {
        # Basic operations
        'add', 'subtract', 'multiply', 'divide', 'plus', 'minus', 'times',
        # Simple concepts
        'area', 'perimeter', 'fraction', 'half', 'quarter', 'third',
        # Concrete objects
        'apple', 'apples', 'toy', 'toys', 'money', 'dollar', 'dollars',
        'pizza', 'slice', 'slices', 'candy', 'candies', 'student', 'students',
        # Basic shapes
        'square', 'rectangle', 'circle', 'triangle',
        # Simple words
        'how many', 'how much', 'total', 'left', 'remaining'
    }
    
    COLLEGE_KEYWORDS = {
        # Calculus
        'derivative', 'integral', 'limit', 'differentiate', 'integrate',
        'slope', 'tangent', 'rate of change',
        # Trigonometry
        'sin', 'cos', 'tan', 'sine', 'cosine', 'tangent',
        'trigonometry', 'trigonometric',
        # Algebra
        'polynomial', 'equation', 'quadratic', 'linear', 'exponential',
        'logarithm', 'factor', 'solve for x',
        # Functions
        'function', 'domain', 'range', 'graph',
        # Probability
        'probability', 'statistics', 'mean', 'median', 'variance',
        # Matrices
        'matrix', 'determinant', 'vector'
    }
    
    UNIVERSITY_KEYWORDS = {
        # Differential equations
        'differential equation', 'ode', 'pde', 'dy/dx', 'partial derivative',
        # Linear algebra
        'eigenvalue', 'eigenvector', 'linear transformation', 'vector space',
        'subspace', 'basis', 'dimension', 'rank', 'nullspace',
        # Abstract algebra
        'group', 'ring', 'field', 'abelian', 'isomorphism', 'homomorphism',
        # Analysis
        'convergence', 'series', 'fourier', 'laplace', 'cauchy',
        'continuous', 'compact', 'topology', 'manifold',
        # Proofs
        'prove', 'proof', 'theorem', 'lemma', 'corollary',
        # Advanced calculus
        'gradient', 'divergence', 'curl', 'green', 'stokes',
        # Complex
        'complex analysis', 'residue', 'contour', 'laurent'
    }
    
    def __init__(self, model_provider: str = None, model_name: str = None):
        """
        Initialize the router.
        
        Args:
            model_provider: AI model provider for agents
            model_name: Specific model name for agents
        """
        self.model_provider = model_provider
        self.model_name = model_name
        
        # Initialize agents (lazy loading)
        self._agents = {}
    
    def _get_agent(self, level: str):
        """
        Get or create an agent for the specified level.
        
        Args:
            level: Education level (school, college, university)
            
        Returns:
            Agent instance
        """
        if level not in self._agents:
            if level == 'school':
                self._agents[level] = SchoolAgent(self.model_provider, self.model_name)
            elif level == 'college':
                self._agents[level] = CollegeAgent(self.model_provider, self.model_name)
            elif level == 'university':
                self._agents[level] = UniversityAgent(self.model_provider, self.model_name)
            else:
                raise ValueError(f"Unknown level: {level}")
        
        return self._agents[level]
    
    def route(self, problem: str, explicit_level: Optional[str] = None) -> tuple:
        """
        Route a problem to the appropriate agent.
        
        Args:
            problem: The math problem to solve
            explicit_level: Optional explicit level specification
            
        Returns:
            Tuple of (agent, confidence_score, detected_level)
        """
        # Method 1: Explicit level (highest priority)
        if explicit_level:
            level = explicit_level.lower()
            if level in ['school', 'college', 'university']:
                return self._get_agent(level), 1.0, level
            else:
                raise ValueError(f"Invalid level: {explicit_level}. Use 'school', 'college', or 'university'")
        
        # Method 2-4: Analyze problem
        detected_level, confidence = self._analyze_problem(problem)
        return self._get_agent(detected_level), confidence, detected_level
    
    def _analyze_problem(self, problem: str) -> tuple:
        """
        Analyze problem to determine appropriate level.
        
        Args:
            problem: The math problem
            
        Returns:
            Tuple of (level, confidence_score)
        """
        problem_lower = problem.lower()
        
        # Initialize scores
        scores = {
            'school': 0.0,
            'college': 0.0,
            'university': 0.0
        }
        
        # Method 2: Keyword analysis (weight: 3)
        keyword_scores = self._analyze_keywords(problem_lower)
        for level, score in keyword_scores.items():
            scores[level] += score * 3
        
        # Method 3: Complexity scoring (weight: 5)
        complexity_score = self._calculate_complexity(problem_lower)
        if complexity_score <= 3:
            scores['school'] += 5
        elif complexity_score <= 7:
            scores['college'] += 5
        else:
            scores['university'] += 5
        
        # Method 4: Domain classification (weight: 2)
        domain = self._classify_domain(problem_lower)
        scores[domain] += 2
        
        # Determine winner
        max_score = max(scores.values())
        if max_score == 0:
            # Default to college if no clear winner
            return 'college', 0.5
        
        detected_level = max(scores, key=scores.get)
        confidence = min(max_score / 10, 1.0)  # Normalize to 0-1
        
        return detected_level, confidence
    
    def _analyze_keywords(self, problem: str) -> Dict[str, float]:
        """
        Analyze keywords in the problem.
        
        Args:
            problem: Lowercased problem string
            
        Returns:
            Dictionary of scores for each level
        """
        scores = {'school': 0, 'college': 0, 'university': 0}
        
        # Check for multi-word phrases first
        for keyword in self.UNIVERSITY_KEYWORDS:
            if ' ' in keyword and keyword in problem:
                scores['university'] += 1
        
        for keyword in self.COLLEGE_KEYWORDS:
            if ' ' in keyword and keyword in problem:
                scores['college'] += 1
        
        for keyword in self.SCHOOL_KEYWORDS:
            if ' ' in keyword and keyword in problem:
                scores['school'] += 1
        
        # Check single words
        words = re.findall(r'\b\w+\b', problem)
        for word in words:
            if word in self.SCHOOL_KEYWORDS:
                scores['school'] += 1
            if word in self.COLLEGE_KEYWORDS:
                scores['college'] += 1
            if word in self.UNIVERSITY_KEYWORDS:
                scores['university'] += 1
        
        return scores
    
    def _calculate_complexity(self, problem: str) -> int:
        """
        Calculate mathematical complexity score (1-10).
        
        Args:
            problem: Lowercased problem string
            
        Returns:
            Complexity score
        """
        complexity = 0
        
        # Check for mathematical symbols
        symbols = {
            r'\d+\s*[+\-×÷]\s*\d+': 1,  # Basic arithmetic
            r'x\^?\d': 2,  # Variables with exponents
            r'[∫∑∏]': 3,  # Integral, sum, product
            r'∂': 4,  # Partial derivative
            r'dy/dx': 3,  # Derivative notation
            r'd/dx': 3,  # Derivative notation
            r'lim': 2,  # Limit
            r'sin|cos|tan': 2,  # Trig functions
            r'log|ln': 2,  # Logarithms
            r'\[.*\]': 2,  # Matrices
            r'∀|∃': 4,  # Universal/existential quantifiers
            r'⇒|→': 3,  # Implication
        }
        
        for pattern, score in symbols.items():
            if re.search(pattern, problem):
                complexity += score
        
        # Check problem length (longer = more complex)
        word_count = len(problem.split())
        if word_count > 20:
            complexity += 2
        elif word_count > 10:
            complexity += 1
        
        # Check for proof-related words
        proof_words = ['prove', 'show that', 'demonstrate', 'theorem', 'lemma']
        if any(word in problem for word in proof_words):
            complexity += 3
        
        return min(complexity, 10)  # Cap at 10
    
    def _classify_domain(self, problem: str) -> str:
        """
        Classify the mathematical domain.
        
        Args:
            problem: Lowercased problem string
            
        Returns:
            Domain level (school, college, or university)
        """
        # University domains
        university_domains = [
            'differential equation', 'eigenvalue', 'eigenvector',
            'vector space', 'linear transformation', 'abstract algebra',
            'topology', 'manifold', 'fourier', 'laplace'
        ]
        
        for domain in university_domains:
            if domain in problem:
                return 'university'
        
        # College domains
        college_domains = [
            'derivative', 'integral', 'limit', 'calculus',
            'trigonometry', 'probability', 'statistics',
            'matrix', 'determinant', 'polynomial'
        ]
        
        for domain in college_domains:
            if domain in problem:
                return 'college'
        
        # Default to school for basic arithmetic
        basic_patterns = [r'\d+\s*[+\-×÷]\s*\d+', 'add', 'subtract', 'multiply', 'divide']
        for pattern in basic_patterns:
            if re.search(pattern, problem):
                return 'school'
        
        # Default to college if unclear
        return 'college'
    
    def get_routing_info(self, problem: str, explicit_level: Optional[str] = None) -> Dict:
        """
        Get detailed routing information without actually routing.
        
        Args:
            problem: The math problem
            explicit_level: Optional explicit level
            
        Returns:
            Dictionary with routing details
        """
        if explicit_level:
            return {
                'detected_level': explicit_level.lower(),
                'confidence': 1.0,
                'method': 'explicit',
                'analysis': None
            }
        
        problem_lower = problem.lower()
        
        # Perform analysis
        keyword_scores = self._analyze_keywords(problem_lower)
        complexity = self._calculate_complexity(problem_lower)
        domain = self._classify_domain(problem_lower)
        detected_level, confidence = self._analyze_problem(problem)
        
        return {
            'detected_level': detected_level,
            'confidence': confidence,
            'method': 'automatic',
            'analysis': {
                'keyword_scores': keyword_scores,
                'complexity': complexity,
                'domain': domain
            }
        }
