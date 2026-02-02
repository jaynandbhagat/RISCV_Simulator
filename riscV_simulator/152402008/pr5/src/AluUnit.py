def AluUnit(rs1,rs2,immediate,alu_action,ALUSrc,pc):
    ALU_result = 0
    alu_zero = 0
    if alu_action == 'add':
        if ALUSrc == '0' :
            ALU_result = rs1 + rs2 
        elif ALUSrc == '1' :
            ALU_result = rs1 + immediate

    elif alu_action == 'sub':
        if ALUSrc == '0' :
            ALU_result = rs1 - rs2 
        elif ALUSrc == '1' :
            ALU_result = rs1 - immediate

    elif alu_action == 'and':
        if ALUSrc == '0' :
            ALU_result = rs1 and rs2 
        elif ALUSrc == '1' :
            ALU_result = rs1 and immediate 

    elif alu_action == 'or':
        if ALUSrc == '0' :
            ALU_result = rs1 or rs2 
        elif ALUSrc == '1' :
            ALU_result = rs1 or immediate 

    elif alu_action == 'xor':
        if ALUSrc == '0' :
            ALU_result = rs1 ^ rs2 
        elif ALUSrc == '1' :
            ALU_result = rs1 ^ immedpiate 

    elif alu_action == 'sll':
        if ALUSrc == '0' :
            ALU_result = rs1 << rs2 
        elif ALUSrc == '1' :
            ALU_result = rs1 << immediate 

    elif alu_action == 'srl':
        if ALUSrc == '0' :
            ALU_result = rs1 >> rs2 
        elif ALUSrc == '1' :
            ALU_result = rs1 >> immediate 

    elif alu_action == 'slt':
        if ALUSrc == '0' :
            if rs1 < rs2 :
                ALU_result  = 1 
            else : 
                ALU_result  = 0
        elif ALUSrc == '1' :
            if ALUSrc == '0' :
                if rs1 < immediate :
                    ALU_result  = 1 
                else : 
                    ALU_result  = 0

    elif alu_action == 'addi':
        ALU_result = rs1 + immediate

    elif alu_action == 'xori':
        ALU_result = rs1 ^ immediate

    elif alu_action == 'ori':
        ALU_result  = rs1 | immediate

    elif alu_action == 'andi':
        ALU_result = rs1 and immediate

    elif alu_action == 'slli':
        ALU_result = rs1 << immediate

    elif alu_action == 'srli':
        ALU_result = rs1 >> immediate

    elif alu_action == 'slti':
        if rs1 < immediate :
            ALU_result  = 1 
        else : 
            ALU_result  = 0

    elif alu_action == 'lw':
        ALU_result = rs1 + immediate

    elif alu_action == 'sw':
        ALU_result = rs1 + immediate

    elif alu_action == 'auipc':
        immediate = immediate<<12
        ALU_result = pc + immediate


    elif alu_action == 'jal' :
        ALU_result = pc + 4
        alu_zero = 1

    elif alu_action == 'rem' :
        ALU_result = rs1 % rs2

    elif alu_action == 'mul' :
        ALU_result = rs1 * rs2
        #print(ALU_result)


    elif alu_action == 'beq' :
        if (rs1 == rs2 ):
            alu_zero = 1
        else:
            alu_zero = 0
    elif alu_action == 'bne' :
        if (rs1 != rs2):
            alu_zero = 1
        else:
            alu_zero = 0
    elif alu_action == 'blt' :
        if (rs1 < rs2):
            alu_zero = 1
        else:
            alu_zero = 0

    elif alu_action == 'bge' :
        if (rs1 >= rs2):
            alu_zero = 1
        else:
            alu_zero = 0
    elif alu_action == 'bge' :
        if (rs1 >= rs2):
            alu_zero = 1
        else:
            alu_zero = 0
            
    return ALU_result , alu_zero



