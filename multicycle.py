# multicycle.py

# Instruction definitions and sample workload

INSTRUCTION_SET = {
    "ADD": "Addition",
    "SUB": "Subtraction",
    "LOAD": "Load from memory",
    "STORE": "Store into memory",
    "BRANCH": "Conditional branch"
}

INITIAL_REGISTERS = {
    "R1": 10,
    "R2": 5,
    "R3": 20
}

SAMPLE_PROGRAM = [
    ("ADD", "R4", "R1", "R2"),
    ("SUB", "R5", "R3", "R2"),
    ("STORE", "R4", 200),
    ("LOAD", "R6", 100),
    ("BRANCH", "R1", "R2", 6),
    ("ADD", "R7", "R1", "R3")
]