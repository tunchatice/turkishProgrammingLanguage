# Turkish Programming Language

## Overview

This project is a Python-based experimental interpreter for a custom Turkish-inspired programming language. It was developed to explore how programming language rules can be represented in code through syntax validation, type checking, expression evaluation, and step-by-step execution.

The language supports custom keywords, variable declarations, assignments, arithmetic and text operations, output statements, and jump-based control flow.

## Features

- Turkish-inspired custom syntax
- Support for three value types:
  - `tam-sayı`
  - `reel-sayı`
  - `metin`
- Variable declaration and assignment
- Expression validation and evaluation
- Arithmetic and text-based operations
- Output commands
- Line jump control with `zıpla`
- Compile-time error detection
- Runtime error detection

## Technologies Used

- Python

## Supported Language Concepts

This project includes logic for:

- lexical and structural validation
- variable name checking
- type checking
- expression parsing
- operator validation
- compile-time checks before execution
- runtime execution of valid programs

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/tunchatice/turkish-programming-language.git
2.	Open the project in a Python environment.
3.	Prepare an input file such as:

  	    input25.tup
4.	Run the Python file:

        python tupdil.py

5.	The program writes the result to:

        output.txt

Example Language Structure

A valid program is expected to begin and end with:
	•	programı başlat.
	•	programı bitir.

The interpreter then processes declarations, assignments, print commands, and jump expressions line by line.

Skills Demonstrated

This project demonstrates:
	•	custom language design
	•	interpreter-style execution
	•	parsing and validation logic
	•	type-aware expression handling
	•	compile-time vs runtime error separation
	•	structured problem solving in Python
