import sys
import argparse
import os
from Ram import *
from fetch import fetch_instruction
#from decode import decode
from AluUnit import *
from AluControl import AluControl
from control_sign import generate_control_signals
from dataMem import dataMem
from register_file import *
from imm_gen import imm_gen
from FetchDecode import *
from DecodeExecute import *
from ExecuteMemory import *
from MemoryWriteback import *
from forwardunit import *
from hazard_detection_unit import *
# Define the base path
base_path = '/home/152402008/cs3160/pr5/programs/bins/'

# # Process the binary instruction
def process_binary_file(instruction):
    lsb_7_bits = instruction[-7:]  
    #opcode = lsb_7_bits
    instruction_type = None
    operation = "Unknown operation"

    # Check opcode for R-Type instructions
    if lsb_7_bits == '0110011':
        instruction_type = 'R-Type'
        funct3_bits = instruction[-15:-12]
        funct7_bits = instruction[-32:-25]
        funct3_value = hex(int(funct3_bits, 2))[2:].zfill(1)
        funct7_value = hex(int(funct7_bits, 2))[2:].zfill(2)
        func = funct3_value + funct7_value
        rs1 = int(instruction[-20:-15], 2)
        rs2 = int(instruction[-24:-20], 2)
        rd = int(instruction[-12:-7], 2)
        return (rs1,rs2,rd)
        

# Text sectiram_text = on function
def text_section(file_path_text):    
    with open(file_path_text ,'rb') as f:
        byte = f.read(4)
        while byte:
            bytestr1 = format(int.from_bytes(byte, byteorder='little'), '032b')
            #print(bytestr1)
            #print(type(bytestr1))
            Ram.instr_mem_sec.append(bytestr1)
            byte = f.read(4)


def data_section(file_path_data):
    ram_data = []
    with open(file_path_data, 'rb') as f:
        byte = f.read(4)
        while byte:
            bytestr2 = format(int.from_bytes(byte, byteorder='little'), '032b')
            ram_data.append(int(bytestr2,2))
            byte = f.read(4)
    
    Ram.data_mem_sec = ram_data

def fetch():
    global pc
    if hazard_detection_unit.pc_write == 1 :
        pc = pc - 4
        hazard_detection_unit.pc_write = 0
    instruction = fetch_instruction(pc)
    FetchDecode.instruction = instruction
    FetchDecode.pc = pc
    FetchDecode.original_pc = pc
    pc = pc + 4

def decode():
    if hazard_detection_unit.if_flush == 1 :
        FetchDecode.instruction = "0"*32
        FetchDecode.pc = 0
        FetchDecode.original_pc = 0
    hazard_detection_unit.instruction = FetchDecode.instruction
    hazard_detection_unit.memread_hazard = DecodeExecute.MemRead
    hazard_detection_unit.rd = DecodeExecute.rd
    hazard_detection_unit.loaduse()
    if hazard_detection_unit.if_flush == 1 :
        FetchDecode.instruction = "0"*32
        FetchDecode.pc = 0
        FetchDecode.original_pc = 0
    
    DecodeExecute.pc = FetchDecode.pc
    DecodeExecute.original_pc = FetchDecode.original_pc
    instruction = FetchDecode.instruction
    rs1 = int(instruction[-20:-15], 2)
    rs2 = int(instruction[-25:-20], 2)
    rd = int(instruction[-12:-7], 2)
    funct3 = (instruction[-15:-12])
    funct7 = (instruction[-32:-25])
    DecodeExecute.rs1 = rs1
    DecodeExecute.rs2 = rs2
    DecodeExecute.funct3 = funct3
    DecodeExecute.funct7 = funct7
    DecodeExecute.rd = rd
    rs1_data = register_file_read(rs1)
    rs2_data = register_file_read(rs2)
    DecodeExecute.rs1_val = rs1_data
    DecodeExecute.rs2_val = rs2_data
    immediate = imm_gen(instruction)
    DecodeExecute.immediate = immediate
    signal = generate_control_signals(instruction[-7:])
    ALUOp = signal['ALUOp']
    MemWrite = signal['MemWrite']
    MemRead = signal['MemRead']
    RegWrite = signal['RegWrite']
    ALUSrc = signal['ALUSrc']
    MemRead = signal['MemRead']
    MemWrite = signal['MemWrite']
    branch = signal["Branch"]
    MemtoReg = signal['MemtoReg']
    alu_action = AluControl(ALUOp,funct3,funct7,MemtoReg)
    DecodeExecute.alu_action = alu_action
    DecodeExecute.MemtoReg = MemtoReg
    DecodeExecute.ALUOp = ALUOp
    DecodeExecute.MemWrite = MemWrite
    DecodeExecute.MemRead = MemRead
    DecodeExecute.RegWrite = RegWrite
    DecodeExecute.ALUSrc = ALUSrc
    DecodeExecute.branch = branch
    DecodeExecute.instruction = instruction
    
def execute():
    if hazard_detection_unit.id_flush == 1:
        DecodeExecute.branch = 0
        DecodeExecute.RegWrite = 0
        DecodeExecute.MemtoReg = 0
        DecodeExecute.ALUOp = '00'
        DecodeExecute.ALUSrc = '0'
        DecodeExecute.MemWrite = 0
        DecodeExecute.MemRead = 0
        DecodeExecute.pc = 0
        DecodeExecute.rs1 = "0"*5
        DecodeExecute.rs2 = "0"*5
        DecodeExecute.rs1_val = "0"*32
        DecodeExecute.rs2_val = "0"*32
        DecodeExecute.immediate = 0
        DecodeExecute.funct3 = "0"*3
        DecodeExecute.funct7 = "0"*6
        DecodeExecute.rd = "0"*5
        DecodeExecute.alu_action = 'NOP'
        DecodeExecute.instruction = '0'*32
        DecodeExecute.original_pc = 0
    pc = DecodeExecute.pc
    ExecuteMemory.original_pc = DecodeExecute.original_pc
    instruction = DecodeExecute.instruction
    RegWrite = DecodeExecute.RegWrite
    branch = DecodeExecute.branch
    MemtoReg = DecodeExecute.MemtoReg
    MemWrite = DecodeExecute.MemWrite
    MemRead = DecodeExecute.MemRead
    alu_action = DecodeExecute.alu_action
    rs1 = DecodeExecute.rs1
    rs2 = DecodeExecute.rs2
    
    rd = DecodeExecute.rd
    immediate = DecodeExecute.immediate
    ALUSrc = DecodeExecute.ALUSrc
    rs1_val = DecodeExecute.rs1_val
    rs2_val = DecodeExecute.rs2_val
    ALU_result,alu_zero = AluUnit(rs1_val,rs2_val,immediate,alu_action,ALUSrc,pc)
    ExecuteMemory.instruction = instruction
    ExecuteMemory.RegWrite = RegWrite
    ExecuteMemory.branch = branch
    ExecuteMemory.MemtoReg = MemtoReg
    ExecuteMemory.MemWrite = MemWrite
    ExecuteMemory.MemRead = MemRead
    ExecuteMemory.rs1 = rs1
    ExecuteMemory.rs2 = rs2
    ExecuteMemory.rs1_val = rs1_val
    ExecuteMemory.rs2_val = rs2_val
    ExecuteMemory.rd = rd
    ExecuteMemory.immediate = immediate
    ExecuteMemory.ALUSrc = ALUSrc
    ExecuteMemory.ALU_result = ALU_result
    ExecuteMemory.alu_zero = alu_zero
    ExecuteMemory.alu_action = alu_action
    ExecuteMemory.pc = pc + immediate
    
def memory():
    hazard_detection_unit.zero = ExecuteMemory.alu_zero
    hazard_detection_unit.branch = ExecuteMemory.branch
    hazard_detection_unit.branchuse()
    ForwardUnit.exmem_writeback_control = ExecuteMemory.RegWrite
    ForwardUnit.memwb_writeback_control = MemoryWriteback.RegWrite 
    ForwardUnit.rs1 = DecodeExecute.rs1
    ForwardUnit.rs2 = DecodeExecute.rs2
    #print("RS2",DecodeExecute.rs2)
    #print("PC",DecodeExecute.original_pc)
    ForwardUnit.rd_mem = ExecuteMemory.rd
    ForwardUnit.rd_wb = MemoryWriteback.rd
      
    ForwardUnit.forwardRs1()
    ForwardUnit.forwardRs2()
    
    if ForwardUnit.forwardrs1 == 2:
        DecodeExecute.rs1_val = ExecuteMemory.ALU_result
    elif ForwardUnit.forwardrs1 == 1:
        DecodeExecute.rs1_val = MemoryWriteback.ALU_result

    
    #print("forward",ForwardUnit.forwardrs2)
    if ForwardUnit.forwardrs2 == 2:
        DecodeExecute.rs2_val = ExecuteMemory.ALU_result
    elif ForwardUnit.forwardrs2 == 1:
        DecodeExecute.rs2_val = MemoryWriteback.ALU_result

    global pc
    MemoryWriteback.original_pc = ExecuteMemory.original_pc
    branch_select = ExecuteMemory.branch and ExecuteMemory.alu_zero
    if branch_select == 1:
        pc = ExecuteMemory.pc
    RegWrite = ExecuteMemory.RegWrite
    MemtoReg = ExecuteMemory.MemtoReg
    MemWrite = ExecuteMemory.MemWrite
    MemRead = ExecuteMemory.MemRead
    ALU_result = ExecuteMemory.ALU_result
    instruction = ExecuteMemory.instruction
    immediate = ExecuteMemory.immediate
    alu_action = ExecuteMemory.alu_action
    #print(f'---alu_action--{alu_action}')
    rd = ExecuteMemory.rd
    rs1 = ExecuteMemory.rs1
    rs2 = ExecuteMemory.rs2
    rs2_data = ExecuteMemory.rs2_val
    read_data = dataMem(ALU_result,rs2_data,MemWrite,MemRead,MemtoReg)
    MemoryWriteback.RegWrite = RegWrite
    MemoryWriteback.rd = rd
    MemoryWriteback.ALU_result = ALU_result
    MemoryWriteback.MemtoReg = MemtoReg
    MemoryWriteback.read_data = read_data
    MemoryWriteback.instruction = instruction
    #print(f'instruction--{instruction}')
    MemoryWriteback.rs1 = rs1
    MemoryWriteback.rs2 = rs2
    MemoryWriteback.immediate = immediate
    MemoryWriteback.alu_action = alu_action
    MemoryWriteback.pc = ExecuteMemory.pc
    
    

def writeback():
    global cycle
    global stalls
    RegWrite = MemoryWriteback.RegWrite
    ALU_result = MemoryWriteback.ALU_result
    original_pc = MemoryWriteback.original_pc
    #print(f"---alu_result--{ALU_result}")
    MemtoReg = MemoryWriteback.MemtoReg
    read_data = MemoryWriteback.read_data
    alu_action = MemoryWriteback.alu_action
    #print(f'---alu_action--{alu_action}')
    rd = MemoryWriteback.rd
    instruction = MemoryWriteback.instruction
    #print(f'instruction--{instruction}')
    rs1 = MemoryWriteback.rs1
    rs2 = MemoryWriteback.rs2
    immediate = MemoryWriteback.immediate
    write_data = 0
    if MemtoReg == 0:
          write_data = ALU_result
    else :
          write_data = read_data
    if RegWrite == 1:
        #print(f'--witedata--{write_data}')
        register_file_write(write_data,rd)
    
    cycle = cycle+1
    #R type
    if instruction[-7:] == '0110011' :
        print(f"{cycle}: {original_pc:#x}: {alu_action}: x{rd}, x{rs1}, x{rs2} => x{rd} = {write_data:#x}")
    #I type
    elif instruction[-7:] == '0010011':
        print(f'{cycle}: {original_pc:#x}: {alu_action}: x{rd}, x{rs1}, {immediate} => x{rd} = {write_data:#x} ')
    #load type
    elif instruction[-7:] == '0000011':
        print(f'{cycle}: {original_pc:#x}: {alu_action}: x{rd}, {immediate}(x{rs1}) => x{rd} = {write_data:#x}')
    #store type
    elif instruction[-7:] == '0100011':
        print(f'{cycle}: {original_pc:#x}: {alu_action}: x{rd}, {immediate}({rs1}) => x{rd} = {write_data:#x}')
    #B type
    elif instruction[-7:] == '1100011':
        print(f"{cycle}: {original_pc:#x}: {alu_action}: x{rs1}, x{rs2}, {MemoryWriteback.pc:#x}")
    #jal type
    elif instruction[-7:] == '1101111':
        print(f"{cycle}: {original_pc:#x}: {alu_action}: {pc:#x}")
    #auipc type
    elif instruction[-7:] == '0010111':
        print(f"{cycle}: {original_pc:#x}: {alu_action}: x{rd} = {immediate:#x}")
    else:
        stalls+=1
        print(f"{cycle}: 0x00000000: NOP: x0, x0, x0")

    
    
    
        
if __name__ == "__main__":
    global pc
    global cycle
    global stalls
    stalls = 0
    parser = argparse.ArgumentParser()
    parser.add_argument('file_prefix', type=str)
    parser.add_argument('--start', type=lambda x: int(x, 16), default=0x80002000)
    parser.add_argument('--max_inst', type=lambda x: int(x), default=50)
    parser.add_argument("--stats", type=str, default="run.stats", help="Name and location of the statistics file (default: run.stats)")
                        
    
    args = parser.parse_args()

    # Build the paths to the text and data sections
    file_path_text = f"{base_path}{args.file_prefix}.r5o.text.bin"
    file_path_data = f"{base_path}{args.file_prefix}.r5o.data.bin"

    # Process the text and data sections
    text_section(file_path_text)
    data_section(file_path_data)
    start_address = args.start
    max_inst = args.max_inst
    pc=start_address
    cycle = 0
    for i in range(0,max_inst) :
        writeback()
        memory()
        execute()
        decode()
        fetch()
        
    #stats file

    total_cycles = args.max_inst

    stats_file_path = os.path.abspath(args.stats)
    command_used = f"python3 {' '.join(sys.argv)}"  
    with open(stats_file_path, 'w') as stats_file:
        stats_file.write(f"{command_used}\n\n")  
        stats_file.write(f"Total cycles: {total_cycles}\n")
        stats_file.write(f"Total instructions: {total_cycles-stalls}\n")

    print(f"Statistics written to {stats_file_path}")
        
        
        
        

