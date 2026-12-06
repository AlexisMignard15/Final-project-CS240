# MiniMIPS

MiniMIPS is a small MIPS-inspired assembly language and reference interpreter created for the CS 240 final project.

## Features

- Eight registers: `r0` through `r7`
- Arithmetic operations
- Logical operations
- Memory load and store
- Labels and jumps
- Conditional branches
- Program output
- Automated tests
- Error handling

Register `r0` is always equal to zero.

## Project Structure

```text
MiniMIPS/
├── minimips.py
├── README.md
├── SPECIFICATION.md
├── PROJECT_PROPOSAL.md
├── examples/
│   └── sum.asm
└── tests/
    └── test_minimips.py
