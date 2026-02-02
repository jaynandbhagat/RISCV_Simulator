.section .data
	.align 2
a:
	.word 70
	.word 80
	.word 40
	.word 20
	.word 10
	.word 30
	.word 50
	.word 60
n:
	.word 8

.section .text
.globl main
main:
	la x10, a
	lw x11, n
	addi x11, x11, -1
loop:
	addi x12, x11, 0
	li x13, 0

loop1:
	slli x14, x13, 2
	add x15, x10, x14
	lw x16, 0(x15)
	lw x17, 4(x15)
	bge x16, x17, loop2
	sw x17, 0(x15)
	sw x16, 4(x15)

loop2:
	addi x13, x13, 1
	blt x13, x11, loop1
	addi x11, x11,-1
	bge x11, x0, loop
	
	

halt:
	j halt
