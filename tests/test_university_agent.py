import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.agents import UniversityAgent


class TestUniversityAgent:
    @pytest.fixture
    def agent(self):
        return UniversityAgent()
    
    def test_agent_initialization(self, agent):
        assert agent is not None
        assert agent.get_level() == "university"
    
    def test_agent_info(self, agent):
        """Test agent info retrieval"""
        info = agent.get_agent_info()
        assert info['level'] == 'university'
        assert 'name' in info
        assert 'description' in info
    
    def test_system_prompt(self, agent):
        """Test that system prompt is appropriate for university level"""
        prompt = agent.get_system_prompt()
        assert 'rigorous' in prompt.lower() or 'proof' in prompt.lower()
        assert 'theorem' in prompt.lower() or 'formal' in prompt.lower()
    
    def test_example_problems(self, agent):
        """Test that example problems are appropriate"""
        examples = agent.get_example_problems()
        assert len(examples) > 0
        assert any('differential' in ex.lower() or 'eigenvalue' in ex.lower() 
                  or 'prove' in ex.lower() for ex in examples)
    
    def test_solve_differential_equation(self, agent):
        """Test solving differential equation"""
        result = agent.solve("Solve dy/dx + y = 0")
        assert result is not None
        assert 'solution' in result or 'error' in result
        
        if 'solution' in result:
            assert result['agent_level'] == 'university'
    
    def test_solve_linear_algebra(self, agent):
        """Test solving linear algebra problem"""
        result = agent.solve("Find the eigenvalues of [[1, 0], [0, 1]]")
        assert result is not None
        assert 'metadata' in result
        assert result['metadata']['agent'] == 'UniversityAgent'
    
    def test_validation(self, agent):
        """Test solution validation"""
        valid_result = {
            'solution': 'λ = 1 (multiplicity 2)',
            'agent_level': 'university'
        }
        assert agent.validate_solution(valid_result) == True


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
