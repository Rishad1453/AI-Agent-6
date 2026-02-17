"""
Agent package initialization
"""

from .base_agent import BaseAgent
from .school_agent import SchoolAgent
from .college_agent import CollegeAgent
from .university_agent import UniversityAgent

__all__ = [
    'BaseAgent',
    'SchoolAgent',
    'CollegeAgent',
    'UniversityAgent'
]
