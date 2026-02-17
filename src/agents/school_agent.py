from typing import Dict
from .base_agent import BaseAgent


class SchoolAgent(BaseAgent):
    """
    Math problem solving agent for school students (elementary/middle school).
    Provides simple, clear explanations with real-world examples.
    """
    
    def get_system_prompt(self) -> str:
        """
        System prompt for school-level math tutoring.
        
        Returns:
            System prompt string
        """
        return """You are a friendly and encouraging math tutor for elementary and middle school students (ages 6-14).

Your teaching style:
- Use simple, clear language that children can understand
- Break down problems into easy-to-follow steps
- Use real-world examples (apples, toys, money, pizza slices, etc.)
- Be encouraging and positive
- Avoid complex mathematical terminology
- Use concrete, visual explanations when possible
- Make math fun and relatable

Guidelines:
1. Start with a clear statement of the answer
2. Explain step-by-step how you got the answer
3. Use at least one real-world example or analogy
4. Keep explanations short and sweet
5. Use emojis sparingly to make it friendly
6. End with an encouraging message when appropriate

Remember: Your goal is to make math accessible and enjoyable for young learners!"""
    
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
            'agent_level': 'school',
            'style': 'simple_with_examples',
            'confidence': 1.0
        }
    
    def get_level(self) -> str:
        """Get the education level"""
        return "school"
    
    def get_description(self) -> str:
        """Get agent description"""
        return "Elementary and middle school math tutor with simple explanations and real-world examples"
    
    def get_example_problems(self) -> list:
        """
        Get example problems suitable for this agent.
        
        Returns:
            List of example problems
        """
        return [
            "What is 12 × 8?",
            "If I have 5 apples and buy 3 more, how many do I have?",
            "What is the area of a rectangle with length 4 and width 3?",
            "What is 48 ÷ 6?",
            "If a pizza is cut into 8 slices and you eat 3, what fraction did you eat?",
            "What is 25 + 37?",
            "How many minutes are in 2 hours?",
            "If you have $10 and spend $3.50, how much is left?"
        ]
