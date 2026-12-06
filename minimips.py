#!/usr/bin/env python3
"""MiniMIPS reference interpreter for the CS 240 final-project prototype."""
from __future__ import annotations
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REG_RE = re.compile(r"^r([0-7])$")

class MiniMIPSError(Exception):
    pass

@dataclass
class Instruction:
    op: str
    args: list[str]
    line: int

class MiniMIPS:
    def __init__(self, program: str, memory_size: int = 256):
        self.instructions, self.labels = self.parse(program)
        self.reg = [0] * 8
        self.memory = [0] * memory_size
        self.pc = 0
        self.output: list[str] = []
        self.steps = 0

    @staticmethod
    def parse(program: str):
        instructions, labels = [], {}
        for number, raw in enumerate(program.splitlines(), 1):
            text = raw.split("#", 1)[0].strip()
            if not text:
                continue
            if ":" in text:
                label, text = text.split(":", 1)
                label = label.strip()
                if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", label):
                    raise MiniMIPSError(f"line {number}: invalid label {label}")
                if label in labels:
                    raise MiniMIPSError(f"line {number}: duplicate label {label}")
                labels[label] = len(instructions)
                text = text.strip()
                if not text:
                    continue
            parts = [p for p in re.split(r"[\s,]+", text) if p]
            instructions.append(Instruction(parts[0].upper(), parts[1:], number))
        return instructions, labels

    def value(self, token: str) -> int:
        m = REG_RE.fullmatch(token.lower())
        if m:
            return self.reg[int(m.group(1))]
        try:
            return int(token, 0)
        except ValueError as exc:
            raise MiniMIPSError(f"line {self.instructions[self.pc].line}: invalid value {token}") from exc

    def register(self, token: str) -> int:
        m = REG_RE.fullmatch(token.lower())
        if not m:
            raise MiniMIPSError(f"line {self.instructions[self.pc].line}: expected r0-r7, got {token}")
        return int(m.group(1))

    def target(self, token: str) -> int:
        if token not in self.labels:
            raise MiniMIPSError(f"line {self.instructions[self.pc].line}: unknown label {token}")
        return self.labels[token]

    def check_arity(self, ins: Instruction, n: int):
        if len(ins.args) != n:
            raise MiniMIPSError(f"line {ins.line}: {ins.op} expects {n} operand(s)")

    def run(self, max_steps: int = 10000) -> list[str]:
        while 0 <= self.pc < len(self.instructions):
            if self.steps >= max_steps:
                raise MiniMIPSError("step limit exceeded (possible infinite loop)")
            ins = self.instructions[self.pc]
            next_pc = self.pc + 1
            op, a = ins.op, ins.args
            if op in {"ADD", "SUB", "MUL", "AND", "OR", "SLT"}:
                self.check_arity(ins, 3); rd, rs, rt = map(self.register, a)
                x, y = self.reg[rs], self.reg[rt]
                self.reg[rd] = {"ADD": x+y, "SUB": x-y, "MUL": x*y,
                                "AND": x&y, "OR": x|y, "SLT": int(x < y)}[op]
            elif op in {"ADDI", "LI"}:
                self.check_arity(ins, 3 if op == "ADDI" else 2)
                if op == "ADDI":
                    rd, rs = self.register(a[0]), self.register(a[1]); self.reg[rd] = self.reg[rs] + self.value(a[2])
                else:
                    self.reg[self.register(a[0])] = self.value(a[1])
            elif op == "LW":
                self.check_arity(ins, 2); rd, addr = self.register(a[0]), self.value(a[1]); self.reg[rd] = self.memory[addr]
            elif op == "SW":
                self.check_arity(ins, 2); rs, addr = self.register(a[0]), self.value(a[1]); self.memory[addr] = self.reg[rs]
            elif op == "BEQ":
                self.check_arity(ins, 3)
                if self.reg[self.register(a[0])] == self.reg[self.register(a[1])]: next_pc = self.target(a[2])
            elif op == "BNE":
                self.check_arity(ins, 3)
                if self.reg[self.register(a[0])] != self.reg[self.register(a[1])]: next_pc = self.target(a[2])
            elif op == "J":
                self.check_arity(ins, 1); next_pc = self.target(a[0])
            elif op == "PRINT":
                self.check_arity(ins, 1); self.output.append(str(self.reg[self.register(a[0])]))
            elif op == "HALT":
                self.check_arity(ins, 0); break
            else:
                raise MiniMIPSError(f"line {ins.line}: unknown instruction {op}")
            self.reg[0] = 0
            self.pc, self.steps = next_pc, self.steps + 1
        return self.output

def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(f"usage: {argv[0]} PROGRAM.asm", file=sys.stderr); return 2
    try:
        output = MiniMIPS(Path(argv[1]).read_text()).run()
        print("\n".join(output))
        return 0
    except (OSError, MiniMIPSError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 1

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
