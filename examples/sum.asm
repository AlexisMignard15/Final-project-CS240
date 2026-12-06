# Add 1+2+3+4+5 and print the result.

LI r1, 1
LI r2, 5
LI r3, 0
LI r4, 1

loop:
ADD r3, r3, r1
ADD r1, r1, r4
SLT r5, r2, r1
BNE r5, r0, done
J loop

done:
PRINT r3
HALT
