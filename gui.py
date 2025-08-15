
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from task_manager import add_task, list_tasks, complete_task, delete_task

class TaskTrackerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Task Tracker")
        self.root.geometry("480x420")
        self.root.configure(bg="#232946")
        self.style = ttk.Style()
        self.set_theme()
        self.create_widgets()
        self.refresh_tasks()

    def set_theme(self):
        self.style.theme_use('clam')
        self.style.configure('TFrame', background="#232946")
        self.style.configure('TLabel', background="#232946", foreground="#eebbc3", font=("Segoe UI", 16, "bold"))
        self.style.configure('TButton', background="#eebbc3", foreground="#232946", font=("Segoe UI", 12, "bold"), borderwidth=0, focusthickness=3, focuscolor='none')
        self.style.map('TButton', background=[('active', '#b8c1ec')])
        self.style.configure('TListbox', background="#121629", foreground="#eebbc3", font=("Segoe UI", 12))

    def create_widgets(self):
        self.frame = ttk.Frame(self.root)
        self.frame.pack(padx=20, pady=20, fill='both', expand=True)

        self.title_label = ttk.Label(self.frame, text="Smart Task Tracker")
        self.title_label.pack(pady=(0, 10))

        self.listbox = tk.Listbox(self.frame, width=50, height=12, bg="#121629", fg="#eebbc3", font=("Segoe UI", 12), selectbackground="#eebbc3", selectforeground="#232946", borderwidth=0, highlightthickness=0)
        self.listbox.pack(pady=(0, 10), fill='both', expand=True)

        btn_frame = ttk.Frame(self.frame)
        btn_frame.pack(fill='x', pady=(0, 10))

        self.add_button = ttk.Button(btn_frame, text="➕ Add Task", command=self.add_task)
        self.add_button.pack(side='left', expand=True, fill='x', padx=2)

        self.complete_button = ttk.Button(btn_frame, text="✔ Complete", command=self.complete_task)
        self.complete_button.pack(side='left', expand=True, fill='x', padx=2)

        self.delete_button = ttk.Button(btn_frame, text="🗑 Delete", command=self.delete_task)
        self.delete_button.pack(side='left', expand=True, fill='x', padx=2)

        self.refresh_button = ttk.Button(self.frame, text="🔄 Refresh", command=self.refresh_tasks)
        self.refresh_button.pack(fill='x', padx=2)

        self.root.bind('<Return>', lambda event: self.add_task())
        self.root.bind('<Delete>', lambda event: self.delete_task())

    def refresh_tasks(self):
        self.listbox.delete(0, tk.END)
        tasks = list_tasks()
        for i, t in enumerate(tasks):
            status = "✓" if t['completed'] else "✗"
            desc = t['description']
            display = f"{i+1}. [{status}] {desc}"
            self.listbox.insert(tk.END, display)

    def add_task(self):
        desc = simpledialog.askstring("Add Task", "Enter task description:", parent=self.root)
        if desc:
            add_task(desc)
            self.refresh_tasks()

    def complete_task(self):
        idx = self.listbox.curselection()
        if not idx:
            messagebox.showwarning("Select Task", "Please select a task to complete.", parent=self.root)
            return
        if complete_task(idx[0]):
            self.refresh_tasks()
        else:
            messagebox.showerror("Error", "Could not complete the selected task.", parent=self.root)

    def delete_task(self):
        idx = self.listbox.curselection()
        if not idx:
            messagebox.showwarning("Select Task", "Please select a task to delete.", parent=self.root)
            return
        if delete_task(idx[0]):
            self.refresh_tasks()
        else:
            messagebox.showerror("Error", "Could not delete the selected task.", parent=self.root)

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskTrackerGUI(root)
    root.mainloop()
