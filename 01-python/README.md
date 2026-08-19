# 01 - Python (Days 1-10)

This section builds Python fluency for AI/ML work and ends with Project 1.

## Material links from roadmap

- Day 1: [Python Tutorial - Introduction](https://docs.python.org/3/tutorial/introduction.html)
- Day 2: [Python Tutorial - Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- Day 3: [Python Tutorial - Defining Functions](https://docs.python.org/3/tutorial/controlflow.html)
- Day 4: [Python Tutorial - Classes](https://docs.python.org/3/tutorial/classes.html)
- Day 5: [Python Tutorial - Modules](https://docs.python.org/3/tutorial/modules.html)
- Day 7: [Python Tutorial - Input and Output](https://docs.python.org/3/tutorial/inputoutput.html)
- Day 8: [NumPy Quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- Day 9: [NumPy Documentation](https://numpy.org/doc/stable/)

## How to use this plan

For each day:

- Learn: read or watch the targeted concept.
- Build: write code files for that day.
- Done when: verify the specific outcome.

## Day-by-day breakdown

1. Day 1 - Environment and Syntax

- Learn: Python setup, variables, numbers, strings, loops.
- Build: day_01/basics.py with min, max, average, median, count from a list.
- Done when: script runs from terminal and handles at least 2 datasets.

2. Day 2 - Data Structures

- Learn: list, tuple, set, dict, iteration patterns.
- Build: day_02/data_structures.py with a fake users dataset.
- Done when: you can filter active users, group users, sort users, and compute average age.

3. Day 3 - Functions

- Learn: function definitions, arguments, return values, lambda, comprehensions.
- Build: day_03/functions.py by refactoring Day 2 logic into reusable functions.
- Done when: each operation is callable independently and returns correct output.

4. Day 4 - Classes and Types

- Learn: classes, objects, dataclasses, type hints.
- Build: day_04/class_types.py using a User dataclass and class-based processing.
- Done when: previous logic works with typed User objects instead of raw dicts.

5. Day 5 - Modules and Virtual Environments

- Learn: imports, package structure, venv, pip, requirements.
- Build: day_05/app with **init**.py, models.py, processing.py, main.py plus requirements.txt.
- Done when: python -m app.main runs from day_05 and imports resolve correctly.

6. Day 6 - Practical Python for ML

- Learn: enumerate, zip, map, filter, comprehensions, generators, \*args, \*\*kwargs.
- Build: 20 small examples and refactor earlier code to idiomatic style.
- Done when: examples are grouped in one file and at least 5 refactors are demonstrated.

7. Day 7 - File I/O, JSON, CSV

- Learn: file reading/writing, csv and json modules.
- Build: load_dataset(), clean_dataset(), save_dataset() utilities.
- Done when: CSV input transforms into cleaned JSON output with reproducible steps.

8. Day 8 - NumPy Basics

- Learn: arrays, shape, dtype, indexing, slicing.
- Build: day_08/numpy_basics.ipynb with creation, slicing, reshape, summary stats.
- Done when: notebook demonstrates each operation with clear outputs.

9. Day 9 - NumPy Math

- Learn: dot product, matrix multiply, transpose, broadcasting, vectorization.
- Build: dot_product(), matrix_multiply(), normalize() manually first, then NumPy compare.
- Done when: manual and NumPy outputs match for test inputs.

10. Day 10 - Project 1: Python Data Analyzer

- Learn: project packaging and CLI workflow.
- Build: end-to-end analyzer that loads CSV, computes stats, cleans data, exports JSON.
- Done when: project runs from one command and includes a short usage guide.

## Deliverables for this section

- Daily code artifacts for Days 1-10
- Project 1 in a runnable form
- One short retrospective note in notes folder
