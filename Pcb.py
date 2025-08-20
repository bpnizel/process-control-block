from enum import Enum, auto

class State(Enum):
    NEW = auto()
    READY = auto()
    RUNNING = auto()
    WAITING = auto()
    TERMINATED = auto()

class Pcb:
    def __init__(self, state: State, process_id, program_counter, registers, memory_limits, list_of_open_files):
        self._state = state
        self._pid = process_id
        self._pc = program_counter
        self._registers = registers
        self._ml = memory_limits
        self._loof = list_of_open_files

    def getState(self):
        return self._state

    def getProcessId(self):
        return self._pid

    def getProgramCounter(self):
        return self._pc

    def getRegisters(self):
        return self._registers

    def MemoryLimits(self):
        return self._ml

    def ListOfOpenFiles(self):
        return self._loof
    

if __name__ == "__main__":
    state = State.NEW
    process_id = {"pid" : 123}
    program_counter = 3
    registers = [5, 10, 2, 2]
    memory_limits = (0, 1001)
    list_of_open_files = ["test.txt","file.csv" ]

    pcb1 = Pcb(state, process_id, program_counter, registers, memory_limits, list_of_open_files)

    print("State: " + str(pcb1.getState()))
    print("Process ID: " + str(pcb1.getProcessId()))
    print("Program Counter: " + str(pcb1.getProgramCounter()))
    print("Registers: " + str(pcb1.getRegisters()))
    print("Memory Limits: " + str(pcb1.MemoryLimits()))
    print("Open Files: " + str(pcb1.ListOfOpenFiles())) 