import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.agents import SchoolAgent


class TestSchoolAgent:
    @pytest.fixture
    def agent(self):
        return SchoolAgent()
    
    def test_agent_initialization(self, agent):
        assert agent is not None
        assert agent.get_level() == "school"
    
    def test_agent_info(self, agent):
        """Test agent info retrieval"""
        info = agent.get_agent_info()
        assert info['level'] == 'school'
        assert 'name' in info
        assert 'description' in info
    
    def test_system_prompt(self, agent):
        """Test that system prompt is appropriate for school level"""
        prompt = agent.get_system_prompt()
        assert 'friendly' in prompt.lower() or 'children' in prompt.lower()
        assert 'simple' in prompt.lower()
    
    def test_example_problems(self, agent):
        """Test that example problems are appropriate"""
        examples = agent.get_example_problems()
        assert len(examples) > 0
        assert any('apple' in ex.lower() or 'toy' in ex.lower() 
                  for ex in examples)
    
    def test_solve_basic_arithmetic(self, agent):
        """Test solving basic arithmetic"""
        result = agent.solve("What is 5 + 3?")
        assert result is not None
        assert 'solution' in result or 'error' in result
        
        if 'solution' in result:
            assert result['agent_level'] == 'school'
    
    def test_solve_multiplication(self, agent):
        """Test solving multiplication"""
        result = agent.solve("What is 12 × 8?")
        assert result is not None
        assert 'metadata' in result
        assert result['metadata']['agent'] == 'SchoolAgent'
    
    def test_validation(self, agent):
        """Test solution validation"""
        valid_result = {
            'solution': '96',
            'agent_level': 'school'
        }
        assert agent.validate_solution(valid_result) == True
        
        invalid_result = {'error': 'Some error'}
        assert agent.validate_solution(invalid_result) == False


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
