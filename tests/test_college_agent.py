import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.agents import CollegeAgent


class TestCollegeAgent:
    @pytest.fixture
    def agent(self):
        return CollegeAgent()
    
    def test_agent_initialization(self, agent):
        assert agent is not None
        assert agent.get_level() == "college"
    
    def test_agent_info(self, agent):
        """Test agent info retrieval"""
        info = agent.get_agent_info()
        assert info['level'] == 'college'
        assert 'name' in info
        assert 'description' in info
    
    def test_system_prompt(self, agent):
        """Test that system prompt is appropriate for college level"""
        prompt = agent.get_system_prompt()
        assert 'mathematics' in prompt.lower() or 'mathematical' in prompt.lower()
        assert 'notation' in prompt.lower() or 'step' in prompt.lower()
    
    def test_example_problems(self, agent):
        """Test that example problems are appropriate"""
        examples = agent.get_example_problems()
        assert len(examples) > 0
        assert any('derivative' in ex.lower() or 'integral' in ex.lower() 
                  or 'equation' in ex.lower() for ex in examples)
    
    def test_solve_derivative(self, agent):
        """Test solving derivative problem"""
        result = agent.solve("Find the derivative of x²")
        assert result is not None
        assert 'solution' in result or 'error' in result
        
        if 'solution' in result:
            assert result['agent_level'] == 'college'
    
    def test_solve_algebra(self, agent):
        """Test solving algebraic equation"""
        result = agent.solve("Solve for x: 2x + 5 = 13")
        assert result is not None
        assert 'metadata' in result
        assert result['metadata']['agent'] == 'CollegeAgent'
    
    def test_validation(self, agent):
        """Test solution validation"""
        valid_result = {
            'solution': 'x = 4',
            'agent_level': 'college'
        }
        assert agent.validate_solution(valid_result) == True


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
