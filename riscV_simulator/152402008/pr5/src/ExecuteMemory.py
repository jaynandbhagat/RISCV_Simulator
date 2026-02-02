class ExecuteMemory:
    RegWrite = 0
    MemtoReg = 0
    branch = 0
    MemWrite = 0
    MemRead = 0
    ALUSrc = '0'
    alu_zero = 0
    rs1 = "0"*5
    rs2 = "0"*5
    ALU_result = "0"*32
    rs1_val = '0'*32
    rs2_val = "0"*32
    rd = "0"*32
    immediate = 0
    instruction = '0'*32
    pc = 0
    alu_action = ''
    original_pc = 0
    
