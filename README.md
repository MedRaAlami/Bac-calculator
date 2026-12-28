# Moroccan Baccalaureate Grade Calculator

A Python-based command-line application for calculating Moroccan Baccalaureate examination averages and determining final result classifications.

## Overview

The Moroccan Baccalaureate Grade Calculator helps students calculate their overall Baccalaureate average based on their regional examination results, national examination results, and continuous assessment grades.

The application supports multiple academic pathways in the Moroccan Baccalaureate system, including Sciences, Economics and Management Sciences, and Science and Technology.

## Supported Academic Pathways

### First Year Baccalaureate (1BAC)

The application supports three major pathways:

- **Science**
- **Economics and Management Sciences**
- **Science and Technology**

### Second Year Baccalaureate (2BAC)

The application supports the following specializations:

**Sciences**
- Mathematical Sciences A
- Mathematical Sciences B
- Physical Sciences
- Life and Earth Sciences
- Agronomic Sciences

**Economics and Management**
- Economic Sciences
- Accounting and Management Sciences

**Science and Technology**
- Electrical Sciences
- Mechanical Sciences

## Academic Pathways

The following diagram provides a simplified overview of the Moroccan Baccalaureate academic pathways supported by this application, from first-year majors (1BAC) to second-year specializations (2BAC).

```mermaid
flowchart TD
    A([Moroccan Baccalaureate]) --> B{1BAC Major}

    B --> C[Science]
    B --> D[Economics and Management Sciences]
    B --> E[Science and Technology]

    C --> F{2BAC Specialization}
    D --> G{2BAC Specialization}
    E --> H{2BAC Specialization}

    F --> I[Mathematical Sciences A]
    F --> J[Mathematical Sciences B]
    F --> K[Physical Sciences]
    F --> L[Life and Earth Sciences]
    F --> M[Agronomic Sciences]

    G --> N[Economic Sciences]
    G --> O[Accounting and Management Sciences]

    H --> P[Electrical Sciences]
    H --> Q[Mechanical Sciences]
```

**Simplified diagram source:** [`bac_majors_tree.mmd`](bac_majors_tree.mmd)

### Detailed Application Flowchart

For a more detailed view, see [`bac_path_tree.mmd`](bac_path_tree.mmd), which documents the examination subjects, academic choices, calculation workflow, zero-grade condition, and final result classification.

## Features

- Calculates regional examination averages.
- Calculates national examination averages.
- Calculates the overall Baccalaureate average using weighted examination results.
- Supports multiple academic pathways and specializations.
- Validates user input, including names, choices, and grades.
- Accepts continuous assessment grades directly or calculates them from two semester scores.
- Detects a zero grade in national examination subjects and applies the application's remedial-exam condition.
- Determines the final result classification.
- Uses a `main()` entry point to prevent the application from executing automatically when imported as a module.

## Calculation Formula

The overall Baccalaureate average is calculated using the following formula:

$$
\text{Overall Average} =
\frac{2N + R + CC}{4}
$$

Where:

- \(N\): National examination average.
- \(R\): Regional examination average.
- \(CC\): Continuous assessment average.

The weighting of each component is:

| **Component** | **Weight** |
|---|---:|
| National examination average | 50% |
| Regional examination average | 25% |
| Continuous assessment (CC) | 25% |

If the student provides two semester scores instead of a continuous assessment grade, the application calculates their average:

$$
CC = \frac{S1 + S2}{2}
$$

Where:

- \(S1\): First semester score.
- \(S2\): Second semester score.

When semester scores are provided, their average is rounded to two decimal places. The overall Baccalaureate average is also rounded to two decimal places.

## Result Classification

The application determines the result classification according to the calculated overall average:

| Overall Average | Classification |
|---|---|
| 16 or above | High Distinction |
| 14 to less than 16 | Distinction |
| 12 to less than 14 | Merit |
| 10 to less than 12 | Pass |
| 7 to less than 10 | Remedial Exam |
| Below 7 | Repeat Second Year |

**Special application condition:** If a student receives a zero in any national examination subject, the application displays the remedial-exam condition regardless of the calculated overall average.

This describes the application's implemented logic and should not be interpreted as independent confirmation of current official examination regulations.

## Requirements

- Python 3 (Tested with Python 3.12.3).
- No external Python packages required.

## Installation

Clone the repository:

```bash
git clone https://github.com/MedRaAlami/Bac-calculator.git
```

Navigate to the project directory:

```bash
cd Bac-calculator
```

## Usage

Run the application:

```bash
python3 bac_calcul.py
```

Follow the interactive prompts to:

1. Enter your first and last name.
2. Select your first-year Baccalaureate major.
3. Enter your regional examination grades.
4. Select your second-year Baccalaureate specialization.
5. Enter your national examination grades.
6. Enter your continuous assessment grade or your two semester scores.

The application then calculates and displays your overall Baccalaureate average and result classification.

### Example Output

Example using a student who receives 12/20 in every examination and assessment component:

```text
Your regional bac exam results:  12.0
Your national bac exam results: 12.0
Full Name: Test Student
Your overall baccalaureate average is:  12.0
Merit
```

## Testing

The project includes automated unit tests using Python's built-in `unittest` framework.

### Manual Testing

Run the application and test different academic pathways, examination grades, and continuous assessment options.

### Automated Testing

Run the test suite from the project root:

```bash
python3 -m unittest -v
```

The tests cover:

- Input validation for names, grades, and choices.
- Student information collection.
- Regional examination calculations across supported pathways.
- National examination calculations across supported specializations.
- Zero-grade detection.
- Continuous assessment calculations.
- Overall average calculations.
- Result classification boundaries and remedial-exam conditions.

## Project Structure

```text
Bac-calculator/
│
├── bac_calcul.py
├── bac_path_tree.mmd
├── bac_majors_tree.mmd
├── README.md
├── LICENSE
├── .gitignore
│
└── tests/
    ├── __init__.py
    └── test_validation.py
```

## Future Improvements

Potential improvements include:

- Additional edge-case and integration tests.
- French and Arabic language support.
- Exporting calculation results.
- A graphical user interface (GUI).
- Further improvements to the application structure and maintainability.

## License

This project is licensed under the **MIT License**.

See the [`LICENSE`](LICENSE) file for details.

## Author

**Mohamed Rayan El Alami**

- GitHub: [@MedRaAlami](https://github.com/MedRaAlami)
