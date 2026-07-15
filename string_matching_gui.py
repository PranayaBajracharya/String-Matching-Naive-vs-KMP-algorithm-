import tkinter as tk
from tkinter import messagebox, ttk
import string_matching as sm


class StringMatchingGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("String Matching Comparison")
        self.root.geometry("750x520")
        self.root.resizable(False, False)

        self.build_ui()

    def build_ui(self):
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill="both", expand=True)

        title = ttk.Label(
            main_frame,
            text="Naive vs KMP String Matching",
            font=("Segoe UI", 18, "bold"),
        )
        title.pack(anchor="w", pady=(0, 20))

        ttk.Label(
            main_frame,
            text="Enter a text and a pattern to compare how both algorithms perform.",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(0, 15))

        input_frame = ttk.LabelFrame(main_frame, text="Inputs", padding=12)
        input_frame.pack(fill="x", pady=(0, 12))

        ttk.Label(input_frame, text="Text:").grid(row=0, column=0, sticky="nw", pady=4)
        self.text_entry = tk.Text(input_frame, height=5, width=80, font=("Segoe UI", 10))
        self.text_entry.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 10))

        ttk.Label(input_frame, text="Pattern:").grid(row=2, column=0, sticky="nw", pady=4)
        self.pattern_entry = tk.Entry(input_frame, font=("Segoe UI", 10))
        self.pattern_entry.grid(row=3, column=0, sticky="ew", pady=(0, 10))

        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=3, column=1, sticky="e", padx=(10, 0))

        ttk.Button(button_frame, text="Run Comparison", command=self.run_comparison).pack(side="left")
        ttk.Button(button_frame, text="Load Example", command=self.load_example).pack(side="left", padx=(8, 0))

        input_frame.columnconfigure(0, weight=1)

        result_frame = ttk.LabelFrame(main_frame, text="Results", padding=12)
        result_frame.pack(fill="both", expand=True)

        self.result_text = tk.Text(result_frame, height=12, width=90, font=("Segoe UI", 10))
        self.result_text.pack(fill="both", expand=True)
        self.result_text.config(state="disabled")

    def run_comparison(self):
        text = self.text_entry.get("1.0", "end").strip()
        pattern = self.pattern_entry.get().strip()

        if not text or not pattern:
            messagebox.showwarning("Missing input", "Please enter both a text and a pattern.")
            return

        naive_matches = sm.naive_search(text, pattern)
        kmp_matches = sm.kmp_search(text, pattern)

        summary = []
        summary.append(f"Text: {text}")
        summary.append(f"Pattern: {pattern}")
        summary.append("")
        summary.append("Naive Search")
        summary.append(f"Matches: {naive_matches}")
        summary.append(f"Comparisons: {sm.naive_comparisons}")
        summary.append("")
        summary.append("KMP Search")
        summary.append(f"Matches: {kmp_matches}")
        summary.append(f"Comparisons: {sm.kmp_comparisons}")
        summary.append("")
        summary.append(
            "Conclusion: "
            + ("KMP used fewer comparisons." if sm.kmp_comparisons < sm.naive_comparisons else "Both used the same number of comparisons.")
        )

        self.display_result("\n".join(summary))

    def load_example(self):
        self.text_entry.delete("1.0", "end")
        self.pattern_entry.delete(0, "end")
        self.text_entry.insert("1.0", "AAAAAAABAAAAAAABAAAAA")
        self.pattern_entry.insert(0, "AAAAAB")

    def display_result(self, message):
        self.result_text.config(state="normal")
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", message)
        self.result_text.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = StringMatchingGUI(root)
    root.mainloop()
