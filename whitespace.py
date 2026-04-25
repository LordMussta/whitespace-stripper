#!/usr/bin/env python3
import tkinter as tk
from tkinter import scrolledtext, font as tkfont
from pathlib import Path


class WhitespaceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Whitespace Stripper")
        self.root.geometry("900x650")

        icon_path = Path(__file__).parent / "eraser.png"
        if icon_path.exists():
            icon = tk.PhotoImage(file=str(icon_path))
            self.root.iconphoto(True, icon)
            self._icon = icon  # keep reference
        self.root.configure(bg="#2b2b2b")

        self._build_toolbar()
        self._build_text_area()
        self._build_status_bar()

        self.text.bind("<Control-v>", self._handle_paste)
        self.text.bind("<Control-V>", self._handle_paste)

    def _build_toolbar(self):
        toolbar = tk.Frame(self.root, bg="#3c3f41", pady=4)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        btn_style = dict(bg="#4c5052", fg="#bbbbbb", relief=tk.FLAT,
                         padx=10, pady=4, cursor="hand2", activebackground="#5c6366")

        tk.Button(toolbar, text="Strip Whitespace", command=self._strip_whitespace,
                  **btn_style).pack(side=tk.LEFT, padx=(8, 4))
        tk.Button(toolbar, text="Copy All", command=self._copy_all,
                  **btn_style).pack(side=tk.LEFT, padx=4)
        tk.Button(toolbar, text="Clear", command=self._clear,
                  **btn_style).pack(side=tk.LEFT, padx=4)

        sep = tk.Frame(toolbar, bg="#666", width=1, height=24)
        sep.pack(side=tk.LEFT, padx=10)

        self.auto_strip_var = tk.BooleanVar(value=True)
        chk = tk.Checkbutton(toolbar, text="Auto-strip on paste",
                              variable=self.auto_strip_var,
                              bg="#3c3f41", fg="#bbbbbb", selectcolor="#3c3f41",
                              activebackground="#3c3f41", activeforeground="#ffffff")
        chk.pack(side=tk.LEFT, padx=4)

    def _build_text_area(self):
        mono = tkfont.Font(family="Monospace", size=11)
        frame = tk.Frame(self.root, bg="#2b2b2b")
        frame.pack(fill=tk.BOTH, expand=True, padx=6, pady=(4, 0))

        self.text = scrolledtext.ScrolledText(
            frame,
            wrap=tk.NONE,
            font=mono,
            bg="#1e1f22",
            fg="#d4d4d4",
            insertbackground="#d4d4d4",
            selectbackground="#214283",
            relief=tk.FLAT,
            padx=8,
            pady=8,
            undo=True,
        )
        self.text.pack(fill=tk.BOTH, expand=True)
        self.text.focus_set()

    def _build_status_bar(self):
        self.status_var = tk.StringVar(value="Ready — paste commands and whitespace will be stripped automatically")
        bar = tk.Label(self.root, textvariable=self.status_var,
                       bg="#3c3f41", fg="#888", anchor=tk.W, padx=8, pady=3)
        bar.pack(side=tk.BOTTOM, fill=tk.X)

    # --- actions ---

    def _strip_whitespace(self):
        content = self.text.get("1.0", tk.END)
        lines = content.splitlines()
        stripped = [line.strip() for line in lines]
        while stripped and stripped[-1] == "":
            stripped.pop()
        self.text.delete("1.0", tk.END)
        self.text.insert("1.0", "\n".join(stripped))
        self._set_status(f"Stripped {len(stripped)} lines")

    def _copy_all(self):
        content = self.text.get("1.0", tk.END).rstrip("\n")
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        self._set_status("Copied to clipboard")

    def _clear(self):
        self.text.delete("1.0", tk.END)
        self._set_status("Cleared")

    def _handle_paste(self, event):
        if not self.auto_strip_var.get():
            return  # fall through to default paste

        try:
            clipboard = self.root.clipboard_get()
        except tk.TclError:
            return "break"

        lines = clipboard.splitlines()
        stripped_text = "\n".join(line.strip() for line in lines)

        # Replace selection if any, otherwise insert at cursor
        try:
            self.text.delete(tk.SEL_FIRST, tk.SEL_LAST)
        except tk.TclError:
            pass

        self.text.insert(tk.INSERT, stripped_text)
        self._set_status(f"Pasted and stripped {len(lines)} lines")
        return "break"  # prevent default paste from also firing

    def _set_status(self, msg):
        self.status_var.set(msg)


if __name__ == "__main__":
    root = tk.Tk()
    app = WhitespaceApp(root)
    root.mainloop()
