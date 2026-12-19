// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Mult.asm

// Multiplies R0 and R1 and stores the result in R2.
// (R0, R1, R2 refer to RAM[0], RAM[1], and RAM[2], respectively.)
// The algorithm is based on repetitive addition.

//// Replace this comment with your code.

// i = 0
// sum = 0
// n = R0

// (LOOP)
// if i >= n GOTO RESULT
// i += 1
// sum += R1
// GOTO LOOP

// (RESULT)
// R2 = sum

// (END)
// GOTO END