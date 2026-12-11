import csv
from cpu1 import MultiCycleCPU


def generate_report():

    cpu = MultiCycleCPU()
    cpu.run_all()

    trace = cpu.trace

    # Export execution trace
    with open("cpu_execution_trace.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Cycle", "State", "Instruction", "Operation"]
        )
        writer.writeheader()
        writer.writerows(trace)

    # Calculate performance statistics
    stats = cpu.get_statistics()
    total_cycles = stats["Clock Cycles"]
    instructions = stats["Instructions"]
    cpi = stats["CPI"]

    # Export performance report
    with open("cpu_performance_report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Performance Metric", "Value"])
        writer.writerow(["Total Clock Cycles", total_cycles])
        writer.writerow(["Completed Instructions", instructions])
        writer.writerow(["Average CPI", round(cpi, 2)])

    print("\nCSV reports generated successfully!")
    print("Total cycles:", total_cycles)
    print("Completed instructions:", instructions)
    print("Average CPI:", round(cpi, 2))


if __name__ == "__main__":
    generate_report()