class Ram:
    instr_mem_sec = []
    data_mem_sec = []

    @classmethod
    def  setSize(cls,data_size) :
        cls.data_mem_sec = [0]* data_size

    @classmethod
    def readMem(cls,secType,address):
        #if address >= 0 :
            if secType == "instr" :
                #print(address)
                address = (address - 0x80002000)//4
                try:
                    return cls.instr_mem_sec[address]
                except:
                    return "0"*32
            elif secType == "data" :
                try:
                    #print(f'address--{address}')
                    address = (address - 0x80008000)//4
                    #print(f'actual_memory---{address}')
                    return cls.data_mem_sec[address]
                except:
                    pass
            else :
                print("Check you section type of memory")


    @classmethod
    def writeMem(cls,address,value):
        address = (address - 0x80008000)//4
        cls.data_mem_sec[address] = value