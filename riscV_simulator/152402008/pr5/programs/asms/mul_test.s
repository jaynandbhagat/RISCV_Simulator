.section .text
.globl main
main:
      li x5, 5
      li x6, 2
      add x9, x0, x0
      mul x7, x5, x6
      rem x8, x5, x6
      
 halt:
	j halt
