# cpu.py

import tkinter as tk
from tkinter import ttk

from cpu1 import MultiCycleCPU


class CPUApplication:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Multi-Cycle CPU Datapath Simulator"
        )

        self.root.geometry("1350x950")
        self.root.minsize(1150, 800)
        self.root.configure(bg="#172033")

        self.cpu = MultiCycleCPU()

        self.create_interface()
        self.refresh_display()

    def create_interface(self):

        title = tk.Label(
            self.root,
            text="MULTI-CYCLE CPU DATAPATH SIMULATOR",
            font=("Arial", 21, "bold"),
            bg="#172033",
            fg="white"
        )

        title.pack(pady=12)

        # Performance statistics

        stats = tk.Frame(
            self.root,
            bg="#172033"
        )

        stats.pack(fill="x", padx=15)

        self.cycle_label = self.create_stat(
            stats, "CLOCK CYCLES", "0"
        )

        self.instruction_label_stat = self.create_stat(
            stats, "INSTRUCTIONS", "0"
        )

        self.cpi_label = self.create_stat(
            stats, "AVERAGE CPI", "0.00"
        )

        # FSM state

        self.state_label = tk.Label(
            self.root,
            text="FSM STATE: FETCH",
            font=("Arial", 15, "bold"),
            bg="#172033",
            fg="#06d6a0"
        )

        self.state_label.pack(pady=12)

        # Datapath diagram

        diagram_frame = tk.LabelFrame(
            self.root,
            text="CPU DATAPATH ARCHITECTURE",
            bg="#172033",
            fg="white",
            font=("Arial", 12, "bold")
        )

        diagram_frame.pack(
            fill="x",
            padx=15,
            pady=8
        )

        self.canvas = tk.Canvas(
            diagram_frame,
            height=170,
            bg="#202d45",
            highlightthickness=0
        )

        self.canvas.pack(fill="x", padx=5, pady=5)

        self.draw_datapath()

        # Bottom status and controls are packed BEFORE the expanding content area.
        # This reserves visible space for the buttons on smaller screens.
        self.message = tk.Label(
            self.root,
            text="CPU ready for simulation",
            bg="#172033",
            fg="white",
            font=("Arial", 11)
        )
        self.message.pack(side="bottom", pady=6)

        controls = tk.Frame(
            self.root,
            bg="#172033"
        )
        controls.pack(side="bottom", pady=10)

        tk.Button(
            controls,
            text="NEXT CLOCK CYCLE",
            command=self.next_cycle,
            bg="#06d6a0",
            fg="black",
            font=("Arial", 11, "bold"),
            width=19
        ).grid(row=0, column=0, padx=8)

        tk.Button(
            controls,
            text="RUN ALL",
            command=self.run_all,
            bg="#118ab2",
            fg="white",
            font=("Arial", 11, "bold"),
            width=14
        ).grid(row=0, column=1, padx=8)

        tk.Button(
            controls,
            text="RESET CPU",
            command=self.reset_cpu,
            bg="#ef476f",
            fg="white",
            font=("Arial", 11, "bold"),
            width=14
        ).grid(row=0, column=2, padx=8)

        # Main content area

        content = tk.Frame(
            self.root,
            bg="#172033"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=8
        )

        # Register file

        register_frame = tk.LabelFrame(
            content,
            text="REGISTER FILE",
            bg="#172033",
            fg="white",
            font=("Arial", 11, "bold")
        )

        register_frame.pack(
            side="left",
            fill="y",
            padx=5
        )

        self.register_labels = {}

        for i in range(8):

            reg = f"R{i}"

            label = tk.Label(
                register_frame,
                text=f"{reg}: 0",
                width=12,
                bg="#334e78",
                fg="white",
                font=("Arial", 11),
                pady=8
            )

            label.pack(padx=8, pady=5)

            self.register_labels[reg] = label

        # Right side

        right = tk.Frame(
            content,
            bg="#172033"
        )

        right.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10
        )

        # Instruction display

        self.current_instruction = tk.Label(
            right,
            text="CURRENT INSTRUCTION: None",
            bg="#263957",
            fg="#ffd166",
            font=("Arial", 11, "bold"),
            pady=12
        )

        self.current_instruction.pack(
            fill="x",
            pady=5
        )

        # Memory display

        memory_frame = tk.LabelFrame(
            right,
            text="DATA MEMORY",
            bg="#172033",
            fg="white"
        )

        memory_frame.pack(fill="x", pady=5)

        self.memory_display = tk.Label(
            memory_frame,
            text="",
            bg="#172033",
            fg="#06d6a0",
            font=("Arial", 11),
            justify="left"
        )

        self.memory_display.pack(
            padx=10,
            pady=10
        )

        # Execution trace

        trace_frame = tk.LabelFrame(
            right,
            text="INSTRUCTION EXECUTION TRACE",
            bg="#172033",
            fg="white"
        )

        trace_frame.pack(
            fill="both",
            expand=True,
            pady=5
        )

        columns = (
            "cycle",
            "state",
            "instruction",
            "operation"
        )

        self.trace_table = ttk.Treeview(
            trace_frame,
            columns=columns,
            show="headings",
            height=9
        )

        headings = {
            "cycle": "Cycle",
            "state": "FSM State",
            "instruction": "Instruction",
            "operation": "Operation"
        }

        widths = {
            "cycle": 60,
            "state": 100,
            "instruction": 190,
            "operation": 340
        }

        for col in columns:

            self.trace_table.heading(
                col,
                text=headings[col]
            )

            self.trace_table.column(
                col,
                width=widths[col],
                anchor="center"
            )

        self.trace_table.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

    def create_stat(self, parent, title, value):

        frame = tk.Frame(
            parent,
            bg="#263957",
            padx=18,
            pady=8
        )

        frame.pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        tk.Label(
            frame,
            text=title,
            bg="#263957",
            fg="#a9c4e8",
            font=("Arial", 9, "bold")
        ).pack()

        label = tk.Label(
            frame,
            text=value,
            bg="#263957",
            fg="white",
            font=("Arial", 18, "bold")
        )

        label.pack()

        return label

    def draw_datapath(self):

        self.canvas.delete("all")

        blocks = [
            ("PC", 15, "FETCH"),
            ("Instruction Memory", 145, "FETCH"),
            ("IR / Decode", 275, "DECODE"),
            ("Register File", 405, "EXECUTE"),
            ("ALU", 535, "EXECUTE"),
            ("Data Memory", 665, "MEMORY"),
            ("MDR / Writeback", 795, "WRITEBACK")
        ]

        self.block_ids = {}

        for name, x, state in blocks:

            rect = self.canvas.create_rectangle(
                x, 40,
                x + 110, 115,
                fill="#334e78",
                outline="white",
                width=2
            )

            self.canvas.create_text(
                x + 55,
                77,
                text=name,
                fill="white",
                font=("Arial", 9, "bold"),
                width=100
            )

            self.block_ids[name] = (rect, state)

        for x in [125, 255, 385, 515, 645, 775]:

            self.canvas.create_line(
                x, 77,
                x + 20, 77,
                fill="#06d6a0",
                arrow=tk.LAST,
                width=2
            )

    def highlight_datapath(self):

        state = self.cpu.state

        for name, (rect, block_state) in self.block_ids.items():

            active = (
                state == block_state
                or (
                    state in ("ADDRESS", "MEMORY_READ", "MEMORY_WRITE")
                    and block_state == "MEMORY"
                )
                or (
                    state == "BRANCH"
                    and name in ("PC", "Register File", "ALU")
                )
            )

            self.canvas.itemconfig(
                rect,
                fill="#06a77d" if active else "#334e78"
            )

    def next_cycle(self):

        try:

            if self.cpu.halted:

                self.message.config(
                    text="Program execution completed!"
                )

                return

            operation = self.cpu.step()

            self.message.config(text=operation)

            self.refresh_display()

        except Exception as error:

            self.message.config(
                text=f"Error: {error}"
            )

    def refresh_display(self):

        stats = self.cpu.get_statistics()

        self.cycle_label.config(
            text=str(self.cpu.total_cycles)
        )

        self.instruction_label_stat.config(
            text=str(self.cpu.instructions_executed)
        )

        self.cpi_label.config(
            text=f"{stats['CPI']:.2f}"
        )

        self.state_label.config(
            text=f"FSM STATE: {self.cpu.state}"
        )

        self.highlight_datapath()

        # Register updates

        for reg, value in self.cpu.registers.items():

            self.register_labels[reg].config(
                text=f"{reg}: {value}"
            )

        # Memory updates

        memory_text = "\n".join(
            f"Address {address}: {value}"
            for address, value in sorted(
                self.cpu.memory.items()
            )
        )

        self.memory_display.config(
            text=memory_text
        )

        # Current instruction

        self.current_instruction.config(
            text=f"CURRENT INSTRUCTION: {self.cpu.ir}"
            if self.cpu.ir is not None
            else "CURRENT INSTRUCTION: None"
        )

        # Execution trace

        self.trace_table.delete(
            *self.trace_table.get_children()
        )

        for entry in self.cpu.trace:

            self.trace_table.insert(
                "",
                "end",
                values=(
                    entry["Cycle"],
                    entry["State"],
                    entry["Instruction"],
                    entry["Operation"]
                )
            )

        if self.cpu.halted:

            self.state_label.config(
                text="FSM STATE: HALTED"
            )

            self.message.config(
                text="Program execution completed!"
            )

    def run_all(self):

        max_cycles = 1000
        steps = 0

        while not self.cpu.halted and steps < max_cycles:
            self.cpu.step()
            steps += 1

        self.refresh_display()

        if not self.cpu.halted:
            self.message.config(
                text=f"Stopped after {max_cycles} cycles (safety limit)."
            )
            return

        self.message.config(
            text="All instructions executed successfully!"
        )

    def reset_cpu(self):

        self.cpu.reset()

        if hasattr(self, "trace_table"):

            self.trace_table.delete(
                *self.trace_table.get_children()
            )

            self.refresh_display()

            self.message.config(
                text="CPU reset successfully!"
            )