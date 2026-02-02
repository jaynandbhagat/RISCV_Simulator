.section .data
	.align 2
n:	
	.word 5
l:
	.word 2
	.word -1
	.word 7
	.word 5
	.word 3

.section .text
.globl main
main:
	li x10, 0
	lw x11, n
	la x12, l
	li x13, 0
	li x15, 2

loop:
	beq x13, x11, halt
	lw x14, 0(x12)
	blt x14, x0, next
	rem x16, x14, x15
	bnez x16, next
	addi x10, x10, 1

next:
	addi x13, x13, 1
	addi x12, x12, 4
	j loop


halt:
	j halt
