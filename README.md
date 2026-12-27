# Moroccan Baccalaureate Grade Calculator

A Python CLI application that calculates the Moroccan Baccalaureate final average based on regional exams, national exams, and continuous assessment.

## Overview

The calculator helps Moroccan students estimate their final Baccalaureate results by reproducing the weighted grading structure.

It calculates:
- Regional examination average (1BAC)
- National examination average (2BAC)
- Continuous assessment average (CC)
- Overall Baccalaureate average
- Final result classification

## Supported Academic Pathways

### First-Year Baccalaureate (1BAC)

- Sciences
- Economics and Management Sciences
- Science and Technology

### Second-Year Baccalaureate (2BAC)

**Mathematical Sciences**
- Mathematical Sciences A
- Mathematical Sciences B
- Switch to Physical Sciences

**Experimental Sciences**
- Physical Sciences
- Life and Earth Sciences
- Agronomic Sciences

**Economics and Management**
- Economic Sciences
- Accounting and Management Sciences

**Science and Technology**
- Electrical Engineering
- Mechanical Engineering

## Features

- Weighted regional and national grade calculations.
- Support for all implemented academic pathways.
- Input validation with retry handling.
- Student information collection.
- Continuous assessment through direct entry or semester averages.
- Detection of zero grades in national examination subjects.
- Automatic remedial-exam condition when a national subject receives zero.
- Final result classification.
- Import-safe execution through a main entry point.

## Calculation Formula

The overall average is calculated as:

`Overall Average = ((2 × National) + Regional + CC) / 4`

The weighting is:
- National examination: 50%
- Regional examination: 25%
- Continuous assessment: 25%

## Result Classification

| Overall Average | Classification |
|---|---|
| 16 or above | High Distinction |
| 14 to below 16 | Distinction |
| 12 to below 14 | Merit |
| 10 to below 12 | Pass |
| 7 to below 10 | Remedial |
| Below 7 | Repeat the second year |

**Important:** A zero in any national examination subject triggers the remedial-exam condition, regardless of the calculated overall average.

## Requirements

- Python 3 (tested with Python 3.12.3)
- No external Python packages required

## How to Run

Clone the repository:

```bash
git clone https://github.com/MedRaAlami/Bac-calculator.git
cd Bac-calculator
```

Run the application:

```bash
python3 bac_calcul.py
```

## Project Structure

```text
Bac-calculator/
├── bac_calcul.py
├── bac_path_tree.mmd
├── README.md
├── .gitignore
└── tests/
    ├── __init__.py
    └── test_validation.py
```

## Testing

The application has been manually tested across:
- All implemented national specialization paths.
- Regional calculation paths.
- Input validation scenarios.
- Zero-grade detection.
- Classification boundaries.
- Complete calculation workflows.

## Running tests

The project includes an automated test suite using Python's built-in `unittest` framework.

To run all tests from the project root:

```bash
python3 -m unittest -v
```

The suite covers input validation, student information, regional and national BAC calculations, and overall result classification.

## Future Improvements

- Expand automated test coverage with additional edge cases and integration tests.
- French and Arabic language support.
- Export results to a file.
- Graphical user interface.

## Author

Mohamed Rayan El Alami

GitHub: [MedRaAlami](https://github.com/MedRaAlami)
