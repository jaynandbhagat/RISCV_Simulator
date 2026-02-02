.section .data
	.align 2
a:
	.word 10

.section .text

.globl main
main:
	la x10, a
	lw x10, 0(x10)
	li x11, 2

	beq x11, x10, prime

	loop:
	rem x12, x10, x11
	beq x12, x0,  not_prime
	addi x11, x11, 1
	beq x11, x10, prime
	beq  x0, x0, loop

	prime:
	li x10, 1
	j halt

	not_prime:
	li x10, -1

halt:
	j halt
