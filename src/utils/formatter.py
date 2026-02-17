from typing import Dict
from datetime import datetime


class ResponseFormatter:
    """
    Formats responses from agents for display.
    """
    
    @staticmethod
    def format_solution(result: Dict, show_metadata: bool = True) -> str:
        """
        Format a solution result for display.
        
        Args:
            result: Solution dictionary from agent
            show_metadata: Whether to show metadata
            
        Returns:
            Formatted string
        """
        output = []
        
        # Header
        output.append("=" * 70)
        output.append("MATH PROBLEM SOLUTION")
        output.append("=" * 70)
        output.append("")
        
        # Main solution
        if 'error' in result and result['error']:
            output.append("❌ ERROR:")
            output.append(result['error'])
        elif 'solution' in result and result['solution']:
            output.append(result['solution'])
        else:
            output.append("No solution available.")
        
        output.append("")
        
        # Metadata
        if show_metadata and 'metadata' in result:
            output.append("-" * 70)
            output.append("METADATA:")
            metadata = result['metadata']
            
            if 'agent' in metadata:
                output.append(f"  Agent: {metadata['agent']}")
            
            if 'model' in metadata:
                output.append(f"  Model: {metadata['model']}")
            
            if result.get('agent_level'):
                output.append(f"  Level: {result['agent_level']}")
            
            if result.get('confidence'):
                confidence_pct = result['confidence'] * 100
                output.append(f"  Confidence: {confidence_pct:.1f}%")
        
        output.append("=" * 70)
        
        return "\n".join(output)
    
    @staticmethod
    def format_routing_info(routing_info: Dict) -> str:
        """
        Format routing information for display.
        
        Args:
            routing_info: Routing information dictionary
            
        Returns:
            Formatted string
        """
        output = []
        
        output.append("=" * 70)
        output.append("ROUTING ANALYSIS")
        output.append("=" * 70)
        output.append("")
        
        output.append(f"Detected Level: {routing_info['detected_level'].upper()}")
        confidence_pct = routing_info['confidence'] * 100
        output.append(f"Confidence: {confidence_pct:.1f}%")
        output.append(f"Method: {routing_info['method']}")
        output.append("")
        
        if routing_info.get('analysis'):
            analysis = routing_info['analysis']
            
            output.append("Keyword Analysis:")
            for level, score in analysis['keyword_scores'].items():
                output.append(f"  {level.capitalize()}: {score}")
            output.append("")
            
            output.append(f"Complexity Score: {analysis['complexity']}/10")
            output.append(f"Detected Domain: {analysis['domain'].capitalize()}")
        
        output.append("=" * 70)
        
        return "\n".join(output)
    
    @staticmethod
    def format_comparison(results: Dict[str, Dict]) -> str:
        """
        Format multiple results for comparison.
        
        Args:
            results: Dictionary mapping level names to result dictionaries
            
        Returns:
            Formatted comparison string
        """
        output = []
        
        output.append("=" * 70)
        output.append("MULTI-LEVEL COMPARISON")
        output.append("=" * 70)
        output.append("")
        
        for level, result in results.items():
            output.append(f"### {level.upper()} AGENT ###")
            output.append("")
            if 'solution' in result:
                output.append(result['solution'])
            output.append("")
            output.append("-" * 70)
            output.append("")
        
        return "\n".join(output)
    
    @staticmethod
    def format_error(error_message: str, problem: str = None) -> str:
        """
        Format an error message.
        
        Args:
            error_message: The error message
            problem: Optional problem that caused the error
            
        Returns:
            Formatted error string
        """
        output = []
        
        output.append("=" * 70)
        output.append("❌ ERROR")
        output.append("=" * 70)
        output.append("")
        
        if problem:
            output.append(f"Problem: {problem}")
            output.append("")
        
        output.append(f"Error: {error_message}")
        output.append("")
        output.append("=" * 70)
        
        return "\n".join(output)
    
    @staticmethod
    def format_agent_info(agent_info: Dict) -> str:
        """
        Format agent information.
        
        Args:
            agent_info: Agent information dictionary
            
        Returns:
            Formatted string
        """
        output = []
        
        output.append(f"Agent: {agent_info['name']}")
        output.append(f"Level: {agent_info['level']}")
        output.append(f"Description: {agent_info['description']}")
        
        if 'model_provider' in agent_info:
            output.append(f"Model Provider: {agent_info['model_provider']}")
        
        if 'model_name' in agent_info:
            output.append(f"Model: {agent_info['model_name']}")
        
        return "\n".join(output)
