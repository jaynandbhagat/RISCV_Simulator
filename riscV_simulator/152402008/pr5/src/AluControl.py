
def AluControl(ALUOp,funct3,funct7,MemtoReg) :
    alu_action = 'NOP'
    if ALUOp == '00' and MemtoReg == 1:
       alu_action = 'lw'

    if ALUOp == '00' and MemtoReg == 0:
       alu_action = 'sw'
       
    elif ALUOp == 'NOP' :
        alu_action = 'NOP'
        
    elif ALUOp == '01' :
        if funct3 == '000':
            alu_action = 'beq'
        elif funct3 == '001':
            alu_action = 'bne'
        elif funct3 == '100':
            alu_action = 'blt'
        elif funct3 == '101':
            alu_action = 'bge'
        elif funct3 == '110':
            alu_action == 'bltu'
        elif funct3 == '111' :
            alu_action == 'bgeu'


    elif ALUOp == '11' :
        if funct3 == '000'  :
            alu_action = 'addi' 
        elif funct3 == '100' :
            alu_action = 'xori'
        elif funct3 == '110' :
            alu_action = 'ori'
        elif funct3 == '111' :
            alu_action = 'andi'
        elif funct3 == '001' :
            alu_action = 'slli'
        elif funct3 == '101' :
            alu_action = 'srli'
        elif funct3 == '010' :
            alu_action = 'sltii'
        elif funct3 == '011' :
            alu_action = 'sltiu'
 

    elif ALUOp == '111' :
        alu_action = 'jal'

    elif ALUOp == None :
        alu_action = 'auipc'

    elif ALUOp == '10' :
        if funct3 == '000' and funct7 == '0000000':
            alu_action = 'add'
        elif funct3 == '000' and funct7 == '0100000':
            alu_action = 'sub'
             
        elif funct3 == '111' and funct7 == '0000000':
            alu_action = 'and'

        elif funct3 == '110' and funct7 == '0000000':
            alu_action = 'or'

        elif funct3 == '100' and funct7 == '0000000':
            alu_action = 'xor'

        elif funct3 == '001' and funct7 == '0000000':
            alu_action = 'sll'

        elif funct3 == '101' and funct7 == '0000000':
            alu_action = 'srl'

        elif funct3 == '010' and funct7 == '0000000':
            alu_action = 'slt'

        elif funct3 == '110' and funct7 == '0000001':
            alu_action = 'rem'

        elif funct3 == '000' and funct7 == '0000001':
            alu_action = 'mul'

        elif funct3 == '100' and funct7 == '0000001':
            alu_action = 'div'

        
    return alu_action    

     