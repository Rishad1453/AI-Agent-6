# Multi-Agent Math Problem Solving System

A sophisticated multi-agent system that routes math problems to specialized agents based on student education level (school, college, university). Each agent provides solutions with appropriate complexity and explanation styles.

## 🎯 Project Overview

This system implements three specialized AI agents:
- **School Agent (Level 1)**: Simple explanations with real-world examples for elementary/middle school students
- **College Agent (Level 2)**: Detailed mathematical steps with proper notation for high school/undergraduate students  
- **University Agent (Level 3)**: Rigorous proofs and formal notation for advanced undergraduate/graduate students

## 🏗️ System Architecture

```
User Input (Problem + Level)
         ↓
    Router System
    (Analyzes & Routes)
         ↓
   ┌─────┴─────┬─────────┐
   ↓           ↓         ↓
School     College   University
Agent       Agent      Agent
   ↓           ↓         ↓
   └─────┬─────┴─────────┘
         ↓
    Formatted Response
```

## 📦 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd AI-Agent-6
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your API keys
```

## 🚀 Usage

### Basic Usage

```python
from src.main import MathProblemSolver

solver = MathProblemSolver()

# Solve a school-level problem
result = solver.solve("What is 12 × 8?", level="school")
print(result)

# Solve a college-level problem
result = solver.solve("Find the derivative of 3x² + 5x", level="college")
print(result)

# Solve a university-level problem
result = solver.solve("Solve dy/dx + y = e^x", level="university")
print(result)
```

### Command Line Interface

```bash
# Run with specific level
python -m src.main --problem "What is 15 + 27?" --level school

# Auto-detect level
python -m src.main --problem "Integrate x² from 0 to 5"

# Interactive mode
python -m src.main --interactive
```

### Running Demonstrations

```bash
python examples/demo.py
```

## 🧪 Testing

Run all tests:
```bash
pytest tests/ -v
```

Run specific agent tests:
```bash
pytest tests/test_school_agent.py -v
pytest tests/test_college_agent.py -v
pytest tests/test_university_agent.py -v
```

## 📊 Agent Features

### School Agent (Level 1)
- ✅ Simple step-by-step explanations
- ✅ Real-world examples (apples, toys, money)
- ✅ Child-friendly language
- ✅ Visual/concrete thinking approach

### College Agent (Level 2)
- ✅ Detailed mathematical steps
- ✅ Proper mathematical notation
- ✅ Learning hints and reinforcement
- ✅ Intermediate formality

### University Agent (Level 3)
- ✅ Rigorous proofs when necessary
- ✅ Formal mathematical notation
- ✅ Theorem references
- ✅ Research/engineering applications

## 📁 Project Structure

```
AI-Agent-6/
├── docs/                  # Documentation
├── src/                   # Source code
│   ├── agents/           # Agent implementations
│   ├── routing/          # Routing logic
│   ├── utils/            # Utilities
│   └── main.py           # Entry point
├── tests/                # Test cases
├── examples/             # Example scripts
└── context.md           # Project planning
```

## 📖 Documentation

- [System Design Document](docs/system_design.md)
- [Reflection Report](docs/reflection_report.md)
- [Project Context](context.md)

## 🎓 Example Test Cases

### School Level
1. "What is 12 × 8?"
2. "If I have 5 apples and buy 3 more, how many do I have?"
3. "What is the area of a rectangle with length 4 and width 3?"

### College Level
1. "Find the derivative of 3x² + 5x"
2. "Solve the equation 2x + 5 = 13"
3. "Calculate sin(π/4)"

### University Level
1. "Solve the differential equation dy/dx + y = e^x"
2. "Find the eigenvalues of [[2,1],[1,2]]"
3. "Prove that the sum of angles in a triangle is 180°"

## 🔧 Configuration

Edit `.env` file:
```
OPENAI_API_KEY=your_openai_key_here
ANTHROPIC_API_KEY=your_anthropic_key_here
MODEL_PROVIDER=openai  # or anthropic
MODEL_NAME=gpt-4
```

## 🤝 Contributing

Contributions are welcome! Please read the contributing guidelines before submitting PRs.

## 📝 License

MIT License - see LICENSE file for details

## 👥 Authors

- Module 9 Assignment Project

## 🙏 Acknowledgments

- Built as part of AI Agent Development course
- Uses OpenAI GPT-4 / Anthropic Claude for intelligent responses
- SymPy for mathematical computations
