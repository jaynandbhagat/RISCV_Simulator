class hazard_detection_unit :
    if_flush = 0
    id_flush = 0
    pc_write = 0
    rd = '0'*5
    branch = 0
    zero = 0
    instruction = None
    memread_hazard = 0
    
    @classmethod
    def loaduse(cls):
        if cls.memread_hazard == 1 :
            rs1 = int(cls.instruction[-20:-15], 2)
            rs2 = int(cls.instruction[-24:-20], 2)
            if rs1 == cls.rd  or rs2 == cls.rd :
                cls.pc_write = 1
                cls.if_flush = 1
            
    @classmethod      
    def branchuse(cls) :
       if cls.branch == 1 and cls.zero==1:
           cls.if_flush = 1
           cls.id_flush = 1
       else:
           cls.if_flush = 0
           cls.id_flush = 0