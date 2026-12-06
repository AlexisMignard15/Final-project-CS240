# MiniMIPS Language Specification

## Machine model

- Eight 32-bit integer registers: `r0` through `r7`.
- `r0` is permanently zero; writes to it are ignored.
- 256 integer memory cells addressed by integers `0` through `255`.
- Program counter addresses instructions, starting at instruction 0.
- Integer arithmetic uses Python integers in the prototype; the final version may enforce signed 32-bit wraparound.

## Syntax

One instruction per line. Operands are separated by spaces or commas. Comments begin with `#`. Labels use `name:` and may appear before an instruction. Register names are lowercase or uppercase-insensitive. Integer literals accept decimal and Python-style `0x` hexadecimal notation.

## Instruction set

| Instruction | Operands | Semantics |
|---|---|---|
| `LI` | `rd, imm` | `rd ← imm` |
| `ADD` | `rd, rs, rt` | `rd ← rs + rt` |
| `ADDI` | `rd, rs, imm` | `rd ← rs + imm` |
| `SUB` | `rd, rs, rt` | `rd ← rs − rt` |
| `MUL` | `rd, rs, rt` | `rd ← rs × rt` |
| `AND` | `rd, rs, rt` | bitwise AND |
| `OR` | `rd, rs, rt` | bitwise OR |
| `SLT` | `rd, rs, rt` | `rd ← 1` when `rs < rt`, otherwise `0` |
| `LW` | `rd, addr` | `rd ← memory[addr]` |
| `SW` | `rs, addr` | `memory[addr] ← rs` |
| `BEQ` | `rs, rt, label` | branch when registers are equal |
| `BNE` | `rs, rt, label` | branch when registers differ |
| `J` | `label` | unconditional jump |
| `PRINT` | `rs` | append register value to program output |
| `HALT` | none | stop execution |

## Errors

The interpreter reports invalid registers, invalid values, unknown labels, duplicate labels, incorrect operand counts, unknown instructions, and execution step-limit exhaustion. A program that does not execute `HALT` before leaving the instruction list terminates naturally in the prototype.

## Example

```asm
LI r1, 2
LI r2, 3
ADD r3, r1, r2
PRINT r3
HALT
```

Expected output: `5`.
