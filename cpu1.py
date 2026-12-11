# cpu1.py

from multicycle import SAMPLE_PROGRAM, INITIAL_REGISTERS


class MultiCycleCPU:

    def __init__(self):

        self.registers = {
            f"R{i}": 0 for i in range(8)
        }

        self.memory = {100: 50}

        self.pc = 0
        self.ir = None
        self.mdr = 0
        self.alu_out = 0
        self.a = 0
        self.b = 0

        self.program = []

        self.state = "FETCH"
        self.halted = False

        self.total_cycles = 0
        self.instructions_executed = 0

        self.trace = []

        self.reset()

    def reset(self):

        self.registers = {
            f"R{i}": 0 for i in range(8)
        }

        self.registers.update(INITIAL_REGISTERS)

        self.memory = {100: 50}

        self.pc = 0
        self.ir = None
        self.mdr = 0
        self.alu_out = 0
        self.a = 0
        self.b = 0

        self.program = list(SAMPLE_PROGRAM)

        self.state = "FETCH"
        self.halted = False

        self.total_cycles = 0
        self.instructions_executed = 0

        self.trace = []

    def load_program(self, program):

        self.reset()
        self.program = list(program)

    def finish_instruction(self):

        self.instructions_executed += 1
        self.state = "FETCH"

    def step(self):

        if self.halted:
            return "CPU is halted"

        current_state = self.state
        operation = ""

        # STATE 1: INSTRUCTION FETCH
        if current_state == "FETCH":

            if self.pc >= len(self.program):

                self.halted = True
                self.state = "HALTED"

                return "Program completed"

            self.ir = self.program[self.pc]

            operation = f"Fetched {self.ir}"

            self.pc += 1
            self.state = "DECODE"

        # STATE 2: INSTRUCTION DECODE
        elif current_state == "DECODE":

            opcode = self.ir[0]

            if opcode in ("ADD", "SUB"):

                _, rd, rs1, rs2 = self.ir

                self.a = self.registers[rs1]
                self.b = self.registers[rs2]

                self.state = "EXECUTE"

            elif opcode in ("LOAD", "STORE"):

                self.state = "ADDRESS"

            elif opcode == "BRANCH":

                self.state = "BRANCH"

            else:

                raise ValueError(
                    f"Unsupported instruction: {opcode}"
                )

            operation = f"Decoded instruction: {opcode}"

        # STATE 3: ALU EXECUTION
        elif current_state == "EXECUTE":

            opcode, rd, rs1, rs2 = self.ir

            if opcode == "ADD":

                self.alu_out = self.a + self.b

            elif opcode == "SUB":

                self.alu_out = self.a - self.b

            operation = (
                f"ALU result = {self.alu_out}"
            )

            self.state = "WRITEBACK"

        # STATE 4: ADDRESS CALCULATION
        elif current_state == "ADDRESS":

            opcode = self.ir[0]

            if opcode == "LOAD":

                _, rd, address = self.ir

            else:

                _, rs, address = self.ir

            self.alu_out = address

            operation = (
                f"Calculated address: {address}"
            )

            if opcode == "LOAD":

                self.state = "MEMORY_READ"

            else:

                self.state = "MEMORY_WRITE"

        # STATE 5: MEMORY READ
        elif current_state == "MEMORY_READ":

            self.mdr = self.memory.get(
                self.alu_out, 0
            )

            operation = (
                f"Read Memory[{self.alu_out}] = {self.mdr}"
            )

            self.state = "WRITEBACK"

        # STATE 6: MEMORY WRITE
        elif current_state == "MEMORY_WRITE":

            _, rs, address = self.ir

            self.memory[address] = self.registers[rs]

            operation = (
                f"Memory[{address}] = "
                f"{self.registers[rs]}"
            )

            self.finish_instruction()

        # STATE 7: REGISTER WRITE BACK
        elif current_state == "WRITEBACK":

            opcode = self.ir[0]

            if opcode in ("ADD", "SUB"):

                rd = self.ir[1]

                self.registers[rd] = self.alu_out

            elif opcode == "LOAD":

                rd = self.ir[1]

                self.registers[rd] = self.mdr

            operation = (
                f"Write back completed: {self.ir}"
            )

            self.finish_instruction()

        # STATE 8: CONDITIONAL BRANCH
        elif current_state == "BRANCH":

            _, rs1, rs2, target = self.ir

            if self.registers[rs1] == self.registers[rs2]:

                self.pc = target

                operation = (
                    f"Branch taken. PC = {target}"
                )

            else:

                operation = "Branch not taken"

            self.finish_instruction()

        # Count one clock cycle for each state operation
        self.total_cycles += 1

        # Save instruction execution trace
        self.trace.append({
            "Cycle": self.total_cycles,
            "State": current_state,
            "Instruction": str(self.ir),
            "Operation": operation
        })

        return operation

    def run_all(self):

        while not self.halted:

            self.step()

        return self.get_statistics()

    def get_statistics(self):

        cpi = (
            self.total_cycles / self.instructions_executed
            if self.instructions_executed > 0
            else 0
        )

        return {
            "Instructions": self.instructions_executed,
            "Clock Cycles": self.total_cycles,
            "CPI": round(cpi, 2)
        }