
def generate_control_signals(opcode):
    
    
    # Initialize control signals
    signals = {
        "RegWrite": 0,
        "ALUSrc": '0',
        "MemtoReg": 0,
        "MemWrite": 0,
        "MemRead": 0,
        "Branch": 0,
        "ALUOp": '00',
        "AUPIC": 0,
        "JAL" : 0
    }
    
    # R-type (opcode = 0110011)
    if opcode == '0110011':
        signals["RegWrite"] = 1
        signals["ALUSrc"] = '0'
        signals["MemtoReg"] = 0
        signals["MemWrite"] = 0
        signals["MemRead"] = 0
        signals["Branch"] = 0
        signals["ALUOp"] = '10'  # ALU performs operation based on funct3/funct7
   
    # Load (opcode = '0000011)
    elif opcode == '0000011':
        signals["RegWrite"] = 1
        signals["ALUSrc"] = '1'
        signals["MemtoReg"] = 1
        signals["MemWrite"] = 0
        signals["MemRead"] = 1
        signals["Branch"] = 0
        signals["ALUOp"] = '00'  # ALU performs addition for address calculation

   
    # Store (opcode = '0100011)
    elif opcode == '0100011':
        signals["RegWrite"] = 0
        signals["ALUSrc"] = '1'
        signals["MemtoReg"] = 0
        signals["MemWrite"] = 1
        signals["MemRead"] = 0
        signals["Branch"] = 0
        signals["ALUOp"] = '00' # ALU performs addition for address calculation


    # Branch (opcode = 1100011)
    elif opcode == '1100011':
        #print(f"opcode")
        signals["RegWrite"] = 0
        signals["ALUSrc"] = '0'
        signals["MemtoReg"] = 0
        signals["MemWrite"] = 0
        signals["MemRead"] = 0
        signals["Branch"] = 1
        signals["ALUOp"] = '01'  # ALU performs subtraction for comparison

    
    #  # immediate (opcode = 0010011)   
    elif opcode == '0010011':
        signals["RegWrite"] = 1
        signals["ALUSrc"] = '1'  # Use immediate value as operand
        signals["MemtoReg"] = 0
        signals["MemWrite"] = 0
        signals["MemRead"] = 0
        signals["Branch"] = 0
        signals["ALUOp"] = '11'

    # AUIPC (opcode = 0010111)
    elif opcode == '0010111' :
        signals["RegWrite"] = 1
        signals["ALUSrc"] = '1'  # Use immediate value as operand
        signals["MemtoReg"] = 0
        signals["MemWrite"] = 0
        signals["MemRead"] = 0
        signals["Branch"] = 0
        signals["ALUOp"] = None
        signals["AUPIC"] = 1

    # Jump and Link (opcode = 1101111)
    elif opcode =='1101111' :
        signals["RegWrite"] = 1
        signals["ALUSrc"] = '1'  # Use immediate value as operand
        signals["MemtoReg"] = 0
        signals["MemWrite"] = 0
        signals["MemRead"] = 0
        signals["Branch"] = 1
        #print(True)
        signals["ALUOp"] = '111'
        signals["AUPIC"] = 0
        signals["JAL"] = 1
        
    elif opcode == '0000000' :
        signals["ALUOp"] = 'nop'


    return signals
