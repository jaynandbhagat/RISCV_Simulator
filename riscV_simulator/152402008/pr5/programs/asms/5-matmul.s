.section .data
	.align 2

a:
	.word 1
	.word 2
	.word 3
	.word 1
	.word 2
	.word 3
	.word 1
	.word 2
	.word 3

b:
	.word 1
	.word 2
	.word 3
	.word 1
	.word 2
	.word 3
	.word 1
	.word 2
	.word 3

c:
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0
	.word 0

.section .text
.globl main
main:
	la x11, a
	la x13, b
	la x15, c
 	li x5, 0
	li x6, 3
	li x7, 0
	li x21, 1


loop1:
 	lw x12, 0(x11)
	lw x14, 0(x13)
	mul x17, x12, x14

	lw x12, 4(x11)
	lw x14, 12(x13)
	mul x18, x12, x14

	lw x12, 8(x11)
	lw x14, 24(x13)
	mul x19, x12, x14

	add x20, x18, x17
	add x19, x19, x20
	beqz x19 , found
counter:
 	sw x19, 0(x15)
	addi x13, x13, 4
	addi x15, x15, 4
	addi x5, x5, 1
	blt x5, x6, loop1

loop2:
	addi x11, x11, 12
	addi x7, x7, 1
	li x5, 0
	addi x13, x13, -12
	blt x7, x6, loop1
	j halt
found:
	li x21, 0
	j counter

halt:
	j halt
