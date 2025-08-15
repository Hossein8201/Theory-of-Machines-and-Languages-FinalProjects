# Theory of Machines and Languages Projects

This repository contains two projects from the Theory of Machines and Languages course, implementing fundamental concepts in formal language theory and automata.

## Project Overview

### Project 1: Context-Free Grammar to Non-Deterministic Pushdown Automaton Converter

**Objective**: Design and implement a system that takes a Context-Free Grammar (CFG) as input and returns an equivalent Non-Deterministic Pushdown Automaton (NPDA) as output. The system handles CFGs that are not necessarily in normal forms.

**Key Features**:
- Converts arbitrary CFGs to Greibach Normal Form (GNF)
- Eliminates epsilon productions, unit productions, and useless symbols
- Removes left recursion
- Generates equivalent NPDA from GNF
- Handles complex grammar transformations

**Implementation Details**:
- `CFGtoGNF.py`: Core converter class implementing CFG normalization algorithms
- `GNFtoNPDA.py`: Converts GNF to NPDA using standard construction methods
- `main.py`: Example usage with sample grammars

**Algorithm Steps**:
1. **Eliminate ε-productions**: Remove nullable transitions while preserving language
2. **Eliminate unit productions**: Remove A → B transitions where both are non-terminals
3. **Eliminate useless symbols**: Remove non-generating and unreachable symbols
4. **Remove left recursion**: Convert left-recursive rules to right-recursive form
5. **Convert to GNF**: Transform to A → aX₁X₂...Xₙ format
6. **Generate NPDA**: Create equivalent pushdown automaton

**Example Grammar**:
```python
cfg = {
    'S': [['a', 'S', 'b'], ['a', 'b'], ['b', 'b']]
}
```

### Project 2: Turing Machine for Language Recognition

**Objective**: Design and implement a Turing Machine that recognizes the language L = {ww | w ∈ {a,b}*}, where strings consist of two identical halves.

**Language Description**:
- **Input Alphabet**: Σ = {a, b}
- **Language**: L = {ww | w ∈ {a,b}*}
- **Examples**: 
  - Accepted: "abab", "aabbaabb", "bbbb"
  - Rejected: "ab", "aab", "abba"

**Implementation Details**:
- `TuringMachine.py`: Non-deterministic Turing Machine implementation
- Uses multi-tape simulation with state transitions
- Implements marking strategy for string matching

**Algorithm Strategy**:
1. **Marking Phase**: Mark first unprocessed symbols as X (for 'a') or Y (for 'b')
2. **Middle Detection**: Find the middle of the string using special markers
3. **Matching Phase**: Verify that corresponding positions contain matching symbols
4. **Acceptance**: Accept only when the entire string matches the pattern ww

**State Machine**:
- **q0**: Initial state, marks first symbol
- **q1, q2**: Process 'a' and 'b' respectively, move to end
- **q5**: Return to start position
- **q6, q7, q8**: Match corresponding symbols
- **q_accept**: Final accepting state
- **q_reject**: Rejection state

## Project Structure

```
P_40133014/
├── codes/
│   ├── P_1/                    # Project 1: CFG to NPDA Converter
│   │   ├── CFGtoGNF.py        # CFG normalization algorithms
│   │   ├── GNFtoNPDA.py       # GNF to NPDA conversion
│   │   └── main.py            # Example usage and testing
│   └── P_2/                    # Project 2: Turing Machine
│       └── TuringMachine.py   # TM implementation for L={ww}
├── FinalProject.pdf            # Project documentation
├── report.pdf                  # Project report
└── README.md                   # This file
```

## Requirements

- **Python 3.6+**
- **No external dependencies** - uses only Python standard library

## Usage

### Project 1: CFG to NPDA Converter

```python
from CFGtoGNF import CFGtoGNFConverter
from GNFtoNPDA import GNFtoNPDAConvertor

# Define your CFG
cfg = {
    'S': [['a', 'S', 'b'], ['a', 'b']]
}

# Convert to GNF
converter = CFGtoGNFConverter(cfg, 'S')
converter.remove_left_recursion()
converter.eliminate_epsilon()
converter.eliminate_unit_productions()
converter.eliminate_useless()
gnf = converter.convert_to_gnf()

# Convert GNF to NPDA
npda = GNFtoNPDAConvertor.gnf_to_npda(gnf, 'S')
npda.print_transitions()
```

### Project 2: Turing Machine

```python
from TuringMachine import NTM

# Test strings
test_strings = ["abab", "aabbaabb", "ab", "aab"]

for s in test_strings:
    machine = NTM(s)
    result = machine.simulate()
    print(f"{s} => {'ACCEPTED' if result else 'REJECTED'}")
```

## Running the Projects

### Project 1
```bash
cd codes/P_1
python main.py
```

### Project 2
```bash
cd codes/P_2
python TuringMachine.py
```

## Key Concepts Demonstrated

### Project 1
- **Context-Free Grammar Normalization**: Converting arbitrary CFGs to standard forms
- **Greibach Normal Form**: A→aX₁X₂...Xₙ format for efficient parsing
- **Pushdown Automata**: Stack-based computation model
- **Grammar Transformations**: Systematic elimination of problematic productions

### Project 2
- **Turing Machine Design**: State-based computation model
- **Language Recognition**: Pattern matching algorithms
- **Non-deterministic Computation**: Multiple computation paths
- **String Processing**: Complex string analysis and validation

## Educational Value

These projects demonstrate fundamental concepts in:
- **Formal Language Theory**: Grammar types and normal forms
- **Automata Theory**: Different computational models and their relationships
- **Algorithm Design**: Systematic problem-solving approaches
- **Computational Complexity**: Understanding of different computation models

## Testing

Both projects include comprehensive test cases:
- **Project 1**: Multiple grammar examples demonstrating various CFG structures
- **Project 2**: Various string patterns testing the ww language recognition

## Future Enhancements

- **Visualization**: Add graphical representation of automata
- **Interactive Interface**: Web-based grammar input and visualization
- **Performance Optimization**: Improve algorithm efficiency for large grammars
- **Extended Language Support**: Support for more complex grammar types

## Contributing

This is an academic project for the Theory of Machines and Languages course. The implementation focuses on educational clarity and correctness rather than production optimization.

## License

This project is created for educational purposes as part of the Theory of Machines and Languages course curriculum.