
def twos_complement(value, bit_width):
    if value >= (1 << (bit_width - 1)):
        value -= (1 << bit_width)
    return value
def imm_gen(instruction):
    immediate = 0
    opcode = instruction[-7:]  
    
    
    # R-type (opcode = 0110011)
    if opcode == '0110011':
        immediate = 0

   # I-type (opcode = 0010011)
    elif opcode == '0010011':
        imm = int(instruction[-32:-20], 2)
        immediate = twos_complement(imm,12)

   # load-type (opcode = 0000011)
    elif opcode == '0000011':
        imm = int(instruction[-32:-20], 2)
        #print(f'imm--{imm}')
        # imm_decimal = str(int(imm,2))
        immediate = twos_complement(imm,12)
        
    # S-type (opcode = 0100011)
    elif opcode == '0100011':
        immediate = int(instruction[-32:-25] + instruction[-12:-7], 2)
        immediate = twos_complement(immediate,12)

    # B-type (opcode = 1100011)
    elif opcode == '1100011':
        imm =  instruction[-32:-31]+instruction[-8:-7]+instruction[-31:-25]+instruction[-12:-8]+"0"
        imm_decimal = int(imm, 2)
        imm_decimal = twos_complement(imm_decimal,13)
        immediate = imm_decimal
    
    # jalr type (opcode = 1100111)
    elif opcode == '1100111':
        immediate = int(instruction[-32:-20], 2)

    # U-type (opcode = 0110111)
    elif opcode == '0110111':
        immediate = int(instruction[-32:-12], 2)

     # U-type (opcode = 0010111)
    elif opcode == '0010111':
        immediate = int(instruction[-32:-12], 2)
        
    # j-type (opcode = 1101111)
    elif opcode == '1101111':
        immediate = int(instruction[-32:-31] + instruction[-20:-12] + instruction[-21:-20] + instruction[-31:-21] + "0", 2)
        immediate = twos_complement(immediate,21)
        immediate = immediate
        #print(f'immidiate_jump---{immediate}')
    return immediate