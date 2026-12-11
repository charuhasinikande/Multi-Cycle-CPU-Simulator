import tkinter as tk
from tkinter import ttk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from cpu1 import MultiCycleCPU


class PerformanceDashboard:

    def __init__(self, root):
        self.root = root
        self.root.title("Multi-Cycle CPU Performance Dashboard")
        self.root.geometry("1100x750")

        self.cpu = MultiCycleCPU()
        self.cpu.run_all()

        self.trace = self.cpu.trace

        self.create_dashboard()

    def create_dashboard(self):

        title = tk.Label(
            self.root,
            text="CPU PERFORMANCE ANALYSIS",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        total_cycles = self.cpu.total_cycles
        instructions = self.cpu.instructions_executed
        cpi = total_cycles / instructions if instructions else 0

        stats_frame = ttk.Frame(self.root)
        stats_frame.pack(fill="x", padx=20, pady=10)

        stats = [
            ("Total Clock Cycles", total_cycles),
            ("Instructions", instructions),
            ("Average CPI", f"{cpi:.2f}")
        ]

        for label, value in stats:
            card = ttk.LabelFrame(stats_frame, text=label)
            card.pack(side="left", expand=True, fill="x", padx=8)
            ttk.Label(
                card,
                text=str(value),
                font=("Arial", 18, "bold")
            ).pack(pady=15)

        figure = Figure(figsize=(10, 5), dpi=100)

        ax1 = figure.add_subplot(221)
        ax2 = figure.add_subplot(222)
        ax3 = figure.add_subplot(212)

        self.plot_instruction_cycles(ax1)
        self.plot_state_distribution(ax2)
        self.plot_cycle_progress(ax3)

        figure.tight_layout(pad=3)

        canvas = FigureCanvasTkAgg(
            figure,
            master=self.root
        )
        canvas.draw()
        canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

    def plot_instruction_cycles(self, ax):

        instruction_cycles = {}

        for entry in self.trace:
            instruction = entry["Instruction"]
            instruction_cycles[instruction] = (
                instruction_cycles.get(instruction, 0) + 1
            )

        labels = list(instruction_cycles.keys())
        values = list(instruction_cycles.values())

        ax.bar(labels, values)
        ax.set_title("Cycles per Instruction")
        ax.set_ylabel("Clock Cycles")
        ax.tick_params(axis="x", rotation=25)

    def plot_state_distribution(self, ax):

        state_counts = {}

        for entry in self.trace:
            state = entry["State"]
            state_counts[state] = state_counts.get(state, 0) + 1

        ax.pie(
            state_counts.values(),
            labels=state_counts.keys(),
            autopct="%1.1f%%"
        )
        ax.set_title("FSM State Distribution")

    def plot_cycle_progress(self, ax):

        cycles = []
        instruction_progress = []

        completed = 0

        for entry in self.trace:
            cycles.append(entry["Cycle"])

            if entry["State"] in [
                "WRITEBACK",
                "MEMORY_WRITE",
                "BRANCH"
            ]:
                completed += 1

            instruction_progress.append(completed)

        ax.plot(cycles, instruction_progress, marker="o")
        ax.set_title("Instruction Completion Progress")
        ax.set_xlabel("Clock Cycle")
        ax.set_ylabel("Completed Instructions")
        ax.grid(True)


if __name__ == "__main__":
    root = tk.Tk()
    app = PerformanceDashboard(root)
    root.mainloop()