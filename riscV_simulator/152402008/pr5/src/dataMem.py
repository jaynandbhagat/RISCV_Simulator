from Ram import *

def dataMem(ALU_result,rs2_data,MemWrite,MemRead,MemtoReg):
  if MemWrite == 1:
    Ram.writeMem(ALU_result,rs2_data)
    
  elif MemRead == 1:
    
    read_data = Ram.readMem('data',ALU_result)
    return read_data
  

  
        

