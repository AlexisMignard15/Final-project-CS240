# MiniMIPS: Custom Assembly Language Implementation

## Project proposal

MiniMIPS is a small assembly language inspired by MIPS. The project will implement a reference interpreter that reads MiniMIPS source code, resolves labels, executes instructions through a fetch/decode/execute loop, and exposes a simple output instruction. The goal is to demonstrate how assembly syntax maps to registers, memory, control flow, and machine execution.

The prototype intentionally has a limited scope so that every component can be tested and explained. The final system can be extended with an assembler that emits numeric machine words and a disassembler that converts those words back to readable instructions.

## User-visible demonstration

The demonstration program computes 1+2+3+4+5 using a loop and prints `15`. Additional tests demonstrate arithmetic, memory load/store, branching, labels, and the immutable zero register.

## Milestone 1 scope

1. Define the instruction set and assembly syntax.
2. Implement parsing and label resolution.
3. Implement the virtual machine and execution loop.
4. Provide a sample program and automated tests.

## Planned extension for the final system

Add a binary assembler/disassembler, richer I/O, and a trace mode showing each executed instruction and register state.
