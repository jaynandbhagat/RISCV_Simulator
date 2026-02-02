.section .data
	.align 2
n:	
	.word 5
.section .text
.globl main
main:
	la x1, n
	lw x12, 0(x1)
	addi x13, x12, 0

decrement:
	addi x13, x13, -1

check:
	beq x13, x0, halt
	mul x12, x12, x13
	j decrement

halt:
	j halt
