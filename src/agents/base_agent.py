from abc import ABC, abstractmethod
from typing import Dict, List, Optional
import os
from dotenv import load_dotenv

load_dotenv()


class BaseAgent(ABC):
    """
    Abstract base class for all math problem solving agents.
    Defines the common interface and shared functionality.
    """
    
    def __init__(self, model_provider: str = None, model_name: str = None):
        """
        Initialize the base agent.
        
        Args:
            model_provider: AI model provider (openai or anthropic)
            model_name: Specific model name to use
        """
        self.model_provider = model_provider or os.getenv('MODEL_PROVIDER', 'openai')
        self.model_name = model_name or os.getenv('MODEL_NAME', 'gpt-4')
        self.max_tokens = int(os.getenv('MAX_TOKENS', 2000))
        self.temperature = float(os.getenv('TEMPERATURE', 0.7))
        
        # Initialize API client
        self._init_client()
    
    def _init_client(self):
        """Initialize the appropriate AI client based on provider"""
        if self.model_provider == 'openai':
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
            except ImportError:
                raise ImportError("OpenAI package not installed. Run: pip install openai")
        elif self.model_provider == 'anthropic':
            try:
                from anthropic import Anthropic
                self.client = Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
            except ImportError:
                raise ImportError("Anthropic package not installed. Run: pip install anthropic")
        else:
            raise ValueError(f"Unsupported model provider: {self.model_provider}")
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """
        Get the system prompt for this agent.
        Must be implemented by each agent subclass.
        
        Returns:
            System prompt string
        """
        pass
    
    @abstractmethod
    def format_response(self, raw_response: str) -> Dict:
        """
        Format the raw AI response according to agent's style.
        Must be implemented by each agent subclass.
        
        Args:
            raw_response: Raw response from AI model
            
        Returns:
            Formatted response dictionary
        """
        pass
    
    def solve(self, problem: str, context: Optional[Dict] = None) -> Dict:
        """
        Solve a math problem.
        
        Args:
            problem: The math problem to solve
            context: Optional context (previous problems, preferences, etc.)
            
        Returns:
            Dictionary containing solution and metadata
        """
        try:
            # Build the prompt
            system_prompt = self.get_system_prompt()
            user_prompt = self._build_user_prompt(problem, context)
            
            # Get response from AI
            raw_response = self._call_ai(system_prompt, user_prompt)
            
            # Format the response
            formatted_response = self.format_response(raw_response)
            
            # Add metadata
            formatted_response['metadata'] = {
                'agent': self.__class__.__name__,
                'model': self.model_name,
                'provider': self.model_provider
            }
            
            return formatted_response
            
        except Exception as e:
            return {
                'error': str(e),
                'solution': None,
                'metadata': {
                    'agent': self.__class__.__name__,
                    'status': 'error'
                }
            }
    
    def _build_user_prompt(self, problem: str, context: Optional[Dict] = None) -> str:
        """
        Build the user prompt with problem and optional context.
        
        Args:
            problem: The math problem
            context: Optional context
            
        Returns:
            Complete user prompt
        """
        prompt = f"Problem: {problem}\n\n"
        
        if context and context.get('previous_problems'):
            prompt += "Previous problems in this session:\n"
            for prev in context['previous_problems'][-3:]:  # Last 3 problems
                prompt += f"- {prev}\n"
            prompt += "\n"
        
        prompt += "Please solve this problem according to your teaching style."
        
        return prompt
    
    def _call_ai(self, system_prompt: str, user_prompt: str) -> str:
        """
        Call the AI API to get a response.
        
        Args:
            system_prompt: System prompt defining agent behavior
            user_prompt: User prompt with the problem
            
        Returns:
            Raw response from AI
        """
        if self.model_provider == 'openai':
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            return response.choices[0].message.content
            
        elif self.model_provider == 'anthropic':
            response = self.client.messages.create(
                model=self.model_name,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": user_prompt}
                ]
            )
            return response.content[0].text
    
    def validate_solution(self, solution: Dict) -> bool:
        """
        Validate the solution for basic correctness.
        Can be overridden by subclasses for specific validation.
        
        Args:
            solution: Solution dictionary to validate
            
        Returns:
            True if valid, False otherwise
        """
        # Basic validation
        if not solution or 'solution' not in solution:
            return False
        
        if solution.get('error'):
            return False
        
        return True
    
    def get_agent_info(self) -> Dict:
        """
        Get information about this agent.
        
        Returns:
            Agent information dictionary
        """
        return {
            'name': self.__class__.__name__,
            'level': self.get_level(),
            'description': self.get_description(),
            'model_provider': self.model_provider,
            'model_name': self.model_name
        }
    
    @abstractmethod
    def get_level(self) -> str:
        """Get the education level this agent serves"""
        pass
    
    @abstractmethod
    def get_description(self) -> str:
        """Get a description of this agent"""
        pass
