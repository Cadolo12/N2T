// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: projects/4/Fill.asm

// Runs an infinite loop that listens to the keyboard input. 
// When a key is pressed (any key), the program blackens the screen,
// i.e. writes "black" in every pixel. When no key is pressed, 
// the screen should be cleared.

//// Replace this comment with your code.

// colour = white
@colour 
M = 0

(LOOP)
// IF KBD = 0 GOTO WHITE
@KBD 
D = M 
@WHITE 
D;JEQ

//  colour = black
@colour
M = -1

// GOTO SET_SCREEN
@SET_SCREEN
0;JMP

(WHITE)
//  colour = white
@colour
M = 0

// GOTO SET_SCREEN
@SET_SCREEN
0;JMP





(SET_SCREEN)
// SET SCREEN TO colour
// i = 0
@i 
M = 0

// n = 8192
@8192  
D=A
@n
M = D

(SCREENLOOP)
// IF i >= n GOTO END
@n
D = M 
@i  
D = M - D
@END 
D;JGE

//  ADDRESS[SCREEN+i] = colour
@SCREEN 
D = A 
@i  
D = D + M
@addr 
M = D
@colour
D = M
@addr 
A = M 
M = D

//  i += 1
@i  
M = M + 1

//  GOTO SCREENLOOP
@SCREENLOOP
0;JMP 




(END)
// GOTO LOOP
@ LOOP
0; JMP

