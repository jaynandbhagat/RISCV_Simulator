.section .data
	.align 2
count:
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
marks:
	.word 2
	.word 3
	.word 0
	.word 5
	.word 10
	.word 7
	.word 1
	.word 10
	.word 10
	.word 8
	.word 9
	.word 6
	.word 7
	.word 8
	.word 2
	.word 4
	.word 5
	.word 0
	.word 9
	.word 1
n:
	.word 20

.section .text
.globl main
main:
	la x13, marks
	la x14, count
	la x28, count
	la x20, n
	lw x20, 0(x20)
	li x17, 0


loop:
	slli x18, x17, 2
	add x19, x18, x13
	lw x15, 0(x19)
	slli x16, x15, 2
	add x14, x14, x16
	lw x8, 0(x14)
	addi x8, x8, 1
	sw x8, 0(x14)
	addi x17, x17, 1
	blt x17, x20, loop


array_trav:
	li x10,11
	li x9,0
	beq x9,x10,halt
	lw x11,0(x28)
	addi x9,x9,1
	addi x28,x28,4
	j array_trav


halt:
	j halt
