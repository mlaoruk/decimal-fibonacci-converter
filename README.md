# Decimal–Fibonacci Converter

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Archived-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

> **Note:** This is an archived portfolio project originally built on Replit and migrated to GitHub for preservation.

## Overview

A menu-driven command-line utility written in Python that converts positive decimal (base-10) integers into Fibonacci-base bitstrings and converts Fibonacci-base bitstrings back into decimal integers.

## Key Features

- **Interactive CLI Menu (`print_menu`, `get_option`):** Runs a continuous terminal loop offering three validated options:
  1. Convert Decimal to Fibonacci
  2. Convert Fibonacci to Decimal
  3. Exit
- **Iterative Fibonacci Generator (`get_fibonacci`):** Computes the $n$-th Fibonacci term ($F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, \dots$) iteratively using dynamic list accumulation (`fib_arr`).
- **Decimal-to-Fibonacci Conversion:** Validates strictly positive integer input via `get_positive_integer()` (rejecting `0`, negative numbers, and non-numeric strings) and constructs a Fibonacci-base representation by matching ascending Fibonacci terms ($F_1, F_2, \dots$) against the remaining decimal value.
- **Fibonacci-to-Decimal Conversion (`convert_to_decimal`):** Evaluates positional bitstrings from right to left, summing each digit multiplied by its corresponding Fibonacci positional weight ($F_{i+1}$), with explicit handling for `'0'`.
- **Zero External Dependencies:** Built purely with Python's standard library.

## Tech Stack & Architecture

- **Language:** Python 3.10+
- **Dependencies:** None (Python Standard Library only)
- **Project Structure:** Single-file CLI application (`main.py`) encapsulating input validation, sequence generation, bidirectional conversion logic, and the interactive control loop.

## How to Run Locally

1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/decimal-fibonacci-converter.git
   cd decimal-fibonacci-converter
   ```

2. Run the program (no package installation required):
   ```bash
   python3 main.py
   ```
