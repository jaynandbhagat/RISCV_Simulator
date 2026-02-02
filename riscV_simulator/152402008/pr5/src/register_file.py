register = [0]*32
def register_file_read(rs1):
    return register[rs1]

def register_file_write(write_data,rd):
    if write_data == None :
        print("none data -----------------------")
    elif rd != 0 :
        register[rd] = write_data
    
   
