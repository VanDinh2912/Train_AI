import sys

sys.stdout.reconfigure(encoding="utf-8")

import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import subprocess
import threading
import os

import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import subprocess
import threading
import os

SRC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TrainGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Crop Disease Training GUI")
        self.root.geometry("600x500")

        # ============ Dataset chọn thư mục ============
        tk.Label(root, text="Train Folder:").pack()
        self.train_entry = tk.Entry(root, width=50)
        self.train_entry.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "dataset", "train"))
        self.train_entry.pack()
        tk.Button(root, text="Browse", command=self.browse_train).pack()

        tk.Label(root, text="Val Folder:").pack()
        self.val_entry = tk.Entry(root, width=50)
        self.val_entry.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "dataset", "val"))
        self.val_entry.pack()
        tk.Button(root, text="Browse", command=self.browse_val).pack()

        # ============ Hyperparams ============
        tk.Label(root, text="Epochs:").pack()
        self.epochs_entry = tk.Entry(root, width=10)
        self.epochs_entry.insert(0, "10")
        self.epochs_entry.pack()

        tk.Label(root, text="Batch Size:").pack()
        self.batch_entry = tk.Entry(root, width=10)
        self.batch_entry.insert(0, "32")
        self.batch_entry.pack()

        # ============ Train button ============
        self.start_btn = tk.Button(
            root, text="Bắt đầu Train", command=self.start_training
        )
        self.start_btn.pack(pady=10)

        # ============ Log output ============
        tk.Label(root, text="Training Logs:").pack()
        self.log_text = scrolledtext.ScrolledText(root, width=70, height=20)
        self.log_text.pack()

    def browse_train(self):
        folder = filedialog.askdirectory()
        if folder:
            self.train_entry.delete(0, tk.END)
            self.train_entry.insert(0, folder)

    def browse_val(self):
        folder = filedialog.askdirectory()
        if folder:
            self.val_entry.delete(0, tk.END)
            self.val_entry.insert(0, folder)

    def start_training(self):
        train_dir = self.train_entry.get()
        val_dir = self.val_entry.get()
        epochs = self.epochs_entry.get()
        batch_size = self.batch_entry.get()

        if not os.path.exists(train_dir) or not os.path.exists(val_dir):
            messagebox.showerror("Lỗi", "Chưa chọn đúng thư mục train/val!")
            return

        # Lệnh train (gọi train.py)
        train_py_path = os.path.join(SRC_DIR, "core", "train.py")
        cmd = [
            "python",
            train_py_path,
            "--train_dir",
            train_dir,
            "--val_dir",
            val_dir,
            "--epochs",
            epochs,
            "--batch_size",
            batch_size,
        ]

        # chạy thread riêng để không treo GUI
        threading.Thread(target=self.run_command, args=(cmd,)).start()

    def run_command(self, cmd):
        process = subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
        )
        for line in iter(process.stdout.readline, ""):
            self.log_text.insert(tk.END, line)
            self.log_text.see(tk.END)
        process.stdout.close()
        process.wait()


if __name__ == "__main__":
    root = tk.Tk()
    app = TrainGUI(root)
    root.mainloop()
