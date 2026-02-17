# System Design Document
## Multi-Agent Math Problem Solving System

**Version:** 1.0  
**Date:** February 2, 2026  
**Author:** Module 9 Assignment

---

## 1. Executive Summary

This document describes the architecture and design of a multi-agent system that routes mathematics problems to specialized agents based on student education level. The system consists of three agents (School, College, University) and a central routing mechanism that intelligently directs problems to the appropriate agent.

---

## 2. System Architecture

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        User Interface                        │
│              (CLI / API / Web Interface)                     │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ↓
┌─────────────────────────────────────────────────────────────┐
│                    Main Controller                           │
│  - Input validation                                          │
│  - Response formatting                                       │
│  - Error handling                                            │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ↓
┌─────────────────────────────────────────────────────────────┐
│                    Router System                             │
│  ┌──────────────────────────────────────────────────┐       │
│  │  Level Detection Engine                          │       │
│  │  - Explicit level input                          │       │
│  │  - Keyword analysis                              │       │
│  │  - Complexity scoring                            │       │
│  │  - Problem domain classification                 │       │
│  └──────────────────────────────────────────────────┘       │
└───────────┬──────────────────┬──────────────────┬───────────┘
            │                  │                  │
            ↓                  ↓                  ↓
┌───────────────────┐ ┌───────────────┐ ┌─────────────────────┐
│  School Agent     │ │ College Agent │ │ University Agent    │
│  (Level 1)        │ │ (Level 2)     │ │ (Level 3)           │
│                   │ │               │ │                     │
│ - Simple steps    │ │ - Detailed    │ │ - Rigorous proofs   │
│ - Real examples   │ │   steps       │ │ - Formal notation   │
│ - Child-friendly  │ │ - Math        │ │ - Theorems          │
│                   │ │   notation    │ │ - Applications      │
└─────────┬─────────┘ └───────┬───────┘ └──────────┬──────────┘
          │                   │                     │
          └───────────────────┴─────────────────────┘
                              │
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   Utilities & Support                        │
│  - Math Solver (SymPy integration)                          │
│  - Response Formatter                                        │
│  - Example Generator                                         │
│  - Validation Tools                                          │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 Component Descriptions

#### 2.2.1 Main Controller
**Responsibility:** Entry point and orchestration
- Validates user input
- Calls router to determine appropriate agent
- Manages response flow
- Handles errors gracefully

#### 2.2.2 Router System
**Responsibility:** Intelligent problem routing
- Analyzes problem complexity
- Detects mathematical concepts
- Routes to appropriate agent
- Provides confidence scores

#### 2.2.3 Agent Layer
**Responsibility:** Specialized problem solving
- Each agent inherits from BaseAgent
- Implements specific solving strategies
- Formats responses according to level
- Maintains consistent interface

#### 2.2.4 Utility Layer
**Responsibility:** Supporting functions
- Mathematical computation (SymPy)
- Response formatting
- Example generation
- Validation and testing

---

## 3. Agent Detection & Routing Logic

### 3.1 Routing Decision Flow

```
User Input: Problem + Optional Level
         ↓
   ┌─────────────┐
   │ Explicit    │ YES → Use specified agent
   │ Level?      │
   └──────┬──────┘
          │ NO
          ↓
   ┌─────────────┐
   │ Keyword     │
   │ Analysis    │
   └──────┬──────┘
          ↓
   ┌─────────────┐
   │ Complexity  │
   │ Scoring     │
   └──────┬──────┘
          ↓
   ┌─────────────┐
   │ Domain      │
   │ Detection   │
   └──────┬──────┘
          ↓
   ┌─────────────┐
   │ Final       │
   │ Decision    │
   └─────────────┘
```

### 3.2 Detection Methods

#### Method 1: Explicit Level Input
**Priority:** Highest  
User directly specifies level (school/college/university)
```python
solver.solve("Find derivative of x²", level="college")
```

#### Method 2: Keyword Analysis
**Priority:** High  
Detect mathematical terms that indicate complexity:

**School Keywords:**
- Basic operations: add, subtract, multiply, divide
- Simple concepts: area, perimeter, fraction
- Concrete objects: apples, money, toys

**College Keywords:**
- derivative, integral, limit, slope
- sin, cos, tan, trigonometry
- polynomial, equation, quadratic
- probability, statistics

**University Keywords:**
- differential equation, eigenvalue, matrix
- proof, theorem, lemma
- topology, manifold, vector space
- Laplace transform, Fourier series

#### Method 3: Complexity Scoring
**Priority:** Medium  
Assign numerical complexity score:
- Arithmetic operations: 1-2
- Algebraic expressions: 3-5
- Calculus problems: 6-8
- Advanced math: 9-10

**Scoring Rules:**
```
Score 1-3  → School Agent
Score 4-7  → College Agent
Score 8-10 → University Agent
```

#### Method 4: Domain Classification
**Priority:** Low  
Classify problem by mathematical domain:
- **Arithmetic/Basic Algebra** → School
- **Calculus/Trigonometry** → College
- **Abstract Algebra/Differential Equations** → University

### 3.3 Routing Algorithm

```python
def route_problem(problem: str, explicit_level: str = None) -> Agent:
    if explicit_level:
        return get_agent_by_level(explicit_level)
    
    # Analyze problem
    keywords = extract_keywords(problem)
    complexity = calculate_complexity(problem)
    domain = classify_domain(problem)
    
    # Score each level
    scores = {
        'school': 0,
        'college': 0,
        'university': 0
    }
    
    # Keyword scoring
    for keyword in keywords:
        if keyword in SCHOOL_KEYWORDS:
            scores['school'] += 3
        elif keyword in COLLEGE_KEYWORDS:
            scores['college'] += 3
        elif keyword in UNIVERSITY_KEYWORDS:
            scores['university'] += 3
    
    # Complexity scoring
    if complexity <= 3:
        scores['school'] += 5
    elif complexity <= 7:
        scores['college'] += 5
    else:
        scores['university'] += 5
    
    # Domain scoring
    scores[domain] += 2
    
    # Return highest scoring agent
    level = max(scores, key=scores.get)
    return get_agent_by_level(level)
```

---

## 4. Agent Communication Flow

### 4.1 Request-Response Pattern

```
┌──────┐    Request     ┌──────────┐    Route     ┌────────┐
│ User │ ────────────> │  Router  │ ──────────> │ Agent  │
└──────┘               └──────────┘              └────────┘
   ↑                                                  │
   │                                                  │
   │              Response                            │
   └──────────────────────────────────────────────────┘
```

### 4.2 Message Format

**Input Message:**
```json
{
    "problem": "What is 12 × 8?",
    "level": "school",
    "context": {
        "previous_problems": [],
        "user_preferences": {}
    }
}
```

**Output Message:**
```json
{
    "solution": "12 × 8 = 96. You can think of it as...",
    "steps": [
        "Step 1: ...",
        "Step 2: ..."
    ],
    "confidence": 0.95,
    "agent": "school",
    "metadata": {
        "complexity": 2,
        "domain": "arithmetic"
    }
}
```

### 4.3 Inter-Agent Communication

While agents operate independently, they share:
- **Common Interface:** All inherit from BaseAgent
- **Shared Utilities:** Math solver, formatters
- **No Direct Communication:** Agents don't talk to each other
- **Stateless Design:** Each request is independent

---

## 5. Agent Specifications

### 5.1 BaseAgent Interface

```python
class BaseAgent(ABC):
    def __init__(self, model_provider, model_name):
        self.model_provider = model_provider
        self.model_name = model_name
    
    @abstractmethod
    def solve(self, problem: str) -> dict:
        """Solve the math problem"""
        pass
    
    @abstractmethod
    def format_response(self, solution: dict) -> str:
        """Format response according to agent style"""
        pass
    
    def validate_solution(self, solution: dict) -> bool:
        """Validate mathematical correctness"""
        pass
```

### 5.2 School Agent Implementation

**Characteristics:**
- Simple, clear steps
- Real-world analogies
- Encouraging tone
- Visual representations

**Prompt Template:**
```
You are a friendly math tutor for elementary/middle school students.
Solve this problem in simple steps using real-world examples.
Avoid complex terminology. Be encouraging and clear.

Problem: {problem}
```

**Example Output Style:**
```
Problem: What is 12 × 8?

Solution:
12 × 8 = 96

Let me explain:
• Think of 12 groups of 8 apples
• That's like having 12 baskets, each with 8 apples
• If we count all the apples: 96 apples total!

Another way: 12 × 8 = (10 × 8) + (2 × 8) = 80 + 16 = 96
```

### 5.3 College Agent Implementation

**Characteristics:**
- Detailed step-by-step solutions
- Proper mathematical notation
- Learning hints
- Intermediate rigor

**Prompt Template:**
```
You are a mathematics tutor for high school and college students.
Provide detailed solutions with proper mathematical notation.
Include helpful hints for understanding.

Problem: {problem}
```

**Example Output Style:**
```
Problem: Find the derivative of f(x) = 3x² + 5x

Solution:
Using the power rule: d/dx[xⁿ] = n·xⁿ⁻¹

f(x) = 3x² + 5x

f'(x) = d/dx[3x²] + d/dx[5x]
      = 3·(2x¹) + 5·(1x⁰)
      = 6x + 5

Answer: f'(x) = 6x + 5

Hint: Remember that constants differentiate to 0, and the 
derivative represents the instantaneous rate of change.
```

### 5.4 University Agent Implementation

**Characteristics:**
- Rigorous mathematical proofs
- Formal notation and theorems
- Research-level detail
- Applications mentioned

**Prompt Template:**
```
You are an advanced mathematics professor for university students.
Provide rigorous solutions with formal notation, theorems, and proofs.
Include theoretical context and applications where relevant.

Problem: {problem}
```

**Example Output Style:**
```
Problem: Solve the differential equation dy/dx + y = eˣ

Solution:
This is a first-order linear ODE of the form y' + P(x)y = Q(x)

Step 1: Find integrating factor μ(x)
P(x) = 1, so μ(x) = e^∫P(x)dx = e^∫1dx = eˣ

Step 2: Multiply through by μ(x)
eˣ(dy/dx) + eˣy = eˣ·eˣ
d/dx[yeˣ] = e²ˣ

Step 3: Integrate both sides
∫d/dx[yeˣ]dx = ∫e²ˣdx
yeˣ = (1/2)e²ˣ + C

Step 4: Solve for y
y = (1/2)eˣ + Ce⁻ˣ

General Solution: y(x) = (1/2)eˣ + Ce⁻ˣ, where C ∈ ℝ

Note: This method applies to any first-order linear ODE. The 
integrating factor technique is fundamental in solving ODEs 
with applications in physics (decay problems, circuits) and 
engineering (control systems).
```

---

## 6. Technology Stack

### 6.1 Core Technologies

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Language | Python 3.8+ | Main implementation |
| AI Model | OpenAI GPT-4 / Claude | Problem solving intelligence |
| Math Engine | SymPy | Symbolic mathematics |
| Testing | pytest | Unit and integration tests |
| Env Management | python-dotenv | Configuration |

### 6.2 Optional Enhancements

- **LangChain:** Agent orchestration framework
- **FastAPI:** Web API interface
- **Streamlit:** Web UI
- **Redis:** Caching layer
- **PostgreSQL:** Problem history storage

---

## 7. Data Flow Diagram

```
┌─────────────┐
│ User Input  │
│ "Solve..."  │
└──────┬──────┘
       │
       ↓
┌─────────────────────┐
│ Input Validation    │
│ - Check format      │
│ - Sanitize input    │
└──────┬──────────────┘
       │
       ↓
┌─────────────────────┐
│ Router Analysis     │
│ - Extract keywords  │
│ - Score complexity  │
│ - Classify domain   │
└──────┬──────────────┘
       │
       ↓
┌─────────────────────┐
│ Agent Selection     │
│ - School / College  │
│   / University      │
└──────┬──────────────┘
       │
       ↓
┌─────────────────────┐
│ Agent Processing    │
│ - Build prompt      │
│ - Call LLM          │
│ - Parse response    │
└──────┬──────────────┘
       │
       ↓
┌─────────────────────┐
│ Math Validation     │
│ - SymPy check       │
│ - Format verify     │
└──────┬──────────────┘
       │
       ↓
┌─────────────────────┐
│ Response Format     │
│ - Apply style       │
│ - Add metadata      │
└──────┬──────────────┘
       │
       ↓
┌─────────────────────┐
│ Return to User      │
└─────────────────────┘
```

---

## 8. Error Handling Strategy

### 8.1 Error Types

1. **Input Errors**
   - Invalid problem format
   - Empty input
   - Unsupported characters

2. **Routing Errors**
   - Unable to determine level
   - Ambiguous problem

3. **Solver Errors**
   - LLM API failure
   - Timeout
   - Invalid response

4. **Validation Errors**
   - Incorrect solution
   - Format mismatch

### 8.2 Error Handling Flow

```python
try:
    # Validate input
    validated_input = validate_problem(user_input)
    
    # Route to agent
    agent = router.route(validated_input)
    
    # Solve problem
    solution = agent.solve(validated_input)
    
    # Validate solution
    if not validate_solution(solution):
        raise ValidationError("Solution validation failed")
    
    return format_response(solution)
    
except InputError as e:
    return error_response("Invalid input", e)
except RoutingError as e:
    # Default to college level
    return route_to_default_agent(user_input)
except APIError as e:
    return error_response("Service unavailable", e)
except ValidationError as e:
    return solution  # Return with warning
except Exception as e:
    log_error(e)
    return error_response("Unexpected error", e)
```

---

## 9. Performance Considerations

### 9.1 Optimization Strategies

1. **Caching**
   - Cache common problems
   - Store problem-solution pairs
   - TTL: 24 hours

2. **Response Time Targets**
   - Simple problems: < 2 seconds
   - Medium problems: < 5 seconds
   - Complex problems: < 10 seconds

3. **Rate Limiting**
   - API calls: 60 per minute
   - Concurrent requests: 10

### 9.2 Scalability

- **Horizontal Scaling:** Multiple agent instances
- **Load Balancing:** Distribute requests
- **Async Processing:** Non-blocking operations

---

## 10. Security Considerations

1. **Input Sanitization**
   - Remove malicious code
   - Limit input length
   - Validate format

2. **API Key Protection**
   - Environment variables
   - Key rotation
   - Access logging

3. **Rate Limiting**
   - Prevent abuse
   - DDoS protection

---

## 11. Future Enhancements

1. **Adaptive Learning**
   - Learn from user interactions
   - Adjust difficulty dynamically

2. **Multi-Modal Support**
   - Image-based problems
   - Handwriting recognition

3. **Collaboration Features**
   - Multi-student sessions
   - Teacher dashboard

4. **Extended Coverage**
   - More education levels
   - Subject expansion (physics, chemistry)

5. **Personalization**
   - Learning style adaptation
   - Progress tracking

---

## 12. Conclusion

This multi-agent system provides a robust, scalable solution for mathematics education across different levels. The modular design allows for easy extension and maintenance, while the intelligent routing ensures students receive appropriate support for their level.

The system prioritizes:
- **Correctness:** Accurate mathematical solutions
- **Appropriateness:** Level-appropriate explanations
- **Clarity:** Clear, understandable responses
- **Extensibility:** Easy to add new features

---

**Document Version:** 1.0  
**Last Updated:** February 2, 2026  
**Status:** Implementation Ready
