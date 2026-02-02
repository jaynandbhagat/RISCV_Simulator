from Ram import Ram
def fetch_instruction(pc):
        instruction = Ram.readMem("instr",pc)
        rs1 = int(instruction[-20:-15], 2)
        rs2 = int(instruction[-25:-20], 2)
        rd = int(instruction[-12:-7], 2)
        return instruction
