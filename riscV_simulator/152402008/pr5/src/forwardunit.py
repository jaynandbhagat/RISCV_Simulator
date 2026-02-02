class ForwardUnit :
    rs1 = '0'*5
    rs2 = '0'*5
    rd_mem = '0'*5
    rd_wb = '0'*5
    forwardrs1 = 0
    forwardrs2 = 0
    exmem_writeback_control = 0
    memwb_writeback_control = 0
    
    @classmethod
    def forwardRs1(cls):
        if cls.rd_mem == cls.rs1 and cls.exmem_writeback_control == 1:
            cls.forwardrs1 = 2
        elif cls.rd_wb == cls.rs1 and cls.memwb_writeback_control == 1:
            cls.forwardrs1 = 1
        else:
            cls.forwardrs1 = 0
    
    @classmethod
    def forwardRs2(cls):
        #print("writeback",cls.rd_wb, cls.rs2)
        if cls.rd_mem == cls.rs2 and cls.exmem_writeback_control == 1:
            cls.forwardrs2 = 2
        elif cls.rd_wb == cls.rs2 and cls.memwb_writeback_control == 1:
            cls.forwardrs2 = 1
        else:
            cls.forwardrs2 = 0