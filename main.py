from tkinter import simpledialog, messagebox, Tk
from a_star_solver import a_star
from visualizer import MissionariesCannibalsVisualizer


def main():
    root = Tk()
    root.withdraw()
    M = int(simpledialog.askstring("Input", "Enter number of Missionaries:"))
    C = int(simpledialog.askstring("Input", "Enter number of Cannibals:"))
    B = int(simpledialog.askstring("Input", "Enter boat capacity:"))
    root.destroy()

    path = a_star(M, C, B)
    if not path:
        messagebox.showerror("No Solution", "No valid solution found for given inputs!")
        return

    window = Tk()
    MissionariesCannibalsVisualizer(window, M, C, path)
    window.mainloop()


if __name__ == "__main__":
    main()
