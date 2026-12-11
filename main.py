# main.py

import tkinter as tk
from cpu import CPUApplication


def main():

    root = tk.Tk()
    application = CPUApplication(root)
    root.mainloop()


if __name__ == "__main__":

    main()