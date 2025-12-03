import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import threading
import os

from git_ops import full_pipeline, GitBusterError

class GitBusterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Git Buster")
        self.geometry("700x450")
        self._build_ui()

    def _build_ui(self):
        # Title
        title = tk.Label(self, text="Git Buster", font=("Consolas", 20, "bold"))
        title.pack(pady=5)

        subtitle = tk.Label(self, text="Drop a project folder → Init → Commit → Push (no dirty spam)",
                            font=("Consolas", 9))
        subtitle.pack(pady=2)

        # Project path row
        frame_path = tk.Frame(self)
        frame_path.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_path, text="Project Folder:", width=14, anchor="w").pack(side="left")

        self.entry_path = tk.Entry(frame_path)
        self.entry_path.pack(side="left", fill="x", expand=True, padx=5)

        btn_browse = tk.Button(frame_path, text="Browse", command=self.browse_folder)
        btn_browse.pack(side="left")

        # Remote URL
        frame_remote = tk.Frame(self)
        frame_remote.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_remote, text="Remote URL:", width=14, anchor="w").pack(side="left")

        self.entry_remote = tk.Entry(frame_remote)
        self.entry_remote.pack(side="left", fill="x", expand=True, padx=5)

        # Branch
        frame_branch = tk.Frame(self)
        frame_branch.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_branch, text="Branch:", width=14, anchor="w").pack(side="left")

        self.entry_branch = tk.Entry(frame_branch)
        self.entry_branch.insert(0, "main")
        self.entry_branch.pack(side="left", fill="x", expand=True, padx=5)

        # Commit message
        frame_msg = tk.Frame(self)
        frame_msg.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_msg, text="Commit msg:", width=14, anchor="w").pack(side="left")

        self.entry_msg = tk.Entry(frame_msg)
        self.entry_msg.pack(side="left", fill="x", expand=True, padx=5)

        # Buttons
        frame_btn = tk.Frame(self)
        frame_btn.pack(fill="x", padx=10, pady=10)

        self.btn_full = tk.Button(frame_btn, text="Full Auto (Init → Commit → Push)",
                                  command=self.run_full_pipeline)
        self.btn_full.pack(side="left", padx=5)

        # Log area
        tk.Label(self, text="Log:").pack(anchor="w", padx=10)

        self.txt_log = scrolledtext.ScrolledText(self, height=12, state="disabled")
        self.txt_log.pack(fill="both", expand=True, padx=10, pady=5)

    def browse_folder(self):
        path = filedialog.askdirectory()
        if path:
            self.entry_path.delete(0, tk.END)
            self.entry_path.insert(0, path)

    def log(self, text: str):
        self.txt_log.configure(state="normal")
        self.txt_log.insert(tk.END, text + "\n")
        self.txt_log.see(tk.END)
        self.txt_log.configure(state="disabled")
        self.update_idletasks()

    def set_buttons_state(self, enabled: bool):
        state = tk.NORMAL if enabled else tk.DISABLED
        self.btn_full.configure(state=state)

    def run_full_pipeline(self):
        path = self.entry_path.get().strip()
        remote = self.entry_remote.get().strip()
        branch = self.entry_branch.get().strip()
        msg = self.entry_msg.get().strip()

        if not path:
            messagebox.showerror("Git Buster", "Please choose a project folder.")
            return

        # Run in background thread so UI doesn't freeze
        thread = threading.Thread(
            target=self._run_pipeline_thread,
            args=(path, remote, branch, msg),
            daemon=True
        )
        thread.start()

    def _run_pipeline_thread(self, path, remote, branch, msg):
        self.set_buttons_state(False)
        self.log("=== Git Buster Run Started ===")
        self.log(f"Project: {path}")
        try:
            logs = full_pipeline(path, remote, branch, msg)
            for line in logs:
                self.log(line)
            self.log("=== Completed successfully ===")
            messagebox.showinfo("Git Buster", "Done! Commit and push completed.")
        except GitBusterError as e:
            self.log(f"[ERROR] {e}")
            messagebox.showerror("Git Buster Error", str(e))
        except Exception as e:
            self.log(f"[UNEXPECTED ERROR] {e}")
            messagebox.showerror("Git Buster Unexpected Error", str(e))
        finally:
            self.set_buttons_state(True)

if __name__ == "__main__":
    app = GitBusterApp()
    app.mainloop()
