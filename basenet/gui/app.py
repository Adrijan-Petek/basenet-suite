from __future__ import annotations
import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from basenet.app.dispatch import generate as generate_net
from basenet.io.json_io import dumps
from basenet.io.dot_io import to_dot
from basenet.layouts.circular import circular_layout
from basenet.layouts.random2d import random_layout
from basenet.utils.version import APP_NAME, APP_VERSION
from basenet.config.defaults import DEFAULT_LAYOUT, DEFAULT_MODEL, DEFAULT_NODES, DEFAULT_P


class BaseNetGUI(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(f"{APP_NAME} — GUI ({APP_VERSION})")
        self.geometry("1100x720")
        self.minsize(980, 620)

        self.model = tk.StringVar(value=DEFAULT_MODEL)
        self.nodes = tk.IntVar(value=DEFAULT_NODES)
        self.p = tk.DoubleVar(value=DEFAULT_P)
        self.directed = tk.BooleanVar(value=False)
        self.weighted = tk.BooleanVar(value=False)
        self.seed = tk.StringVar(value="")
        self.layout = tk.StringVar(value=DEFAULT_LAYOUT)

        self.status = tk.StringVar(value="Ready.")
        self._net = None
        self._coords = {}

        self._build()

    def _build(self) -> None:
        root = ttk.Frame(self, padding=12)
        root.pack(fill="both", expand=True)

        left = ttk.Frame(root)
        left.pack(side="left", fill="y", padx=(0, 12))

        right = ttk.Frame(root)
        right.pack(side="right", fill="both", expand=True)

        ttk.Label(left, text="Controls", font=("Arial", 12, "bold")).pack(anchor="w")

        form = ttk.Frame(left)
        form.pack(fill="x", pady=(10, 8))

        ttk.Label(form, text="Model").grid(row=0, column=0, sticky="w")
        ttk.Combobox(form, textvariable=self.model, state="readonly",
                     values=["erdos_renyi", "barabasi_albert", "watts_strogatz"], width=18)                .grid(row=0, column=1, sticky="w", padx=(8, 0))

        ttk.Label(form, text="Nodes").grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Spinbox(form, from_=1, to=600, textvariable=self.nodes, width=10)                .grid(row=1, column=1, sticky="w", padx=(8, 0), pady=(8, 0))

        ttk.Label(form, text="Edge p (ER)").grid(row=2, column=0, sticky="w", pady=(8, 0))
        ttk.Spinbox(form, from_=0.0, to=1.0, increment=0.01, format="%.2f", textvariable=self.p, width=10)                .grid(row=2, column=1, sticky="w", padx=(8, 0), pady=(8, 0))

        ttk.Checkbutton(form, text="Directed (ER)", variable=self.directed)                .grid(row=3, column=0, columnspan=2, sticky="w", pady=(8, 0))
        ttk.Checkbutton(form, text="Weighted (ER)", variable=self.weighted)                .grid(row=4, column=0, columnspan=2, sticky="w", pady=(4, 0))

        ttk.Label(form, text="Layout").grid(row=5, column=0, sticky="w", pady=(10, 0))
        ttk.Combobox(form, textvariable=self.layout, state="readonly",
                     values=["circular", "random"], width=18)                .grid(row=5, column=1, sticky="w", padx=(8, 0), pady=(10, 0))

        ttk.Label(form, text="Seed").grid(row=6, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(form, textvariable=self.seed, width=12).grid(row=6, column=1, sticky="w", padx=(8, 0), pady=(8, 0))

        btns = ttk.Frame(left)
        btns.pack(fill="x", pady=(10, 0))
        ttk.Button(btns, text="Generate", command=self.on_generate).pack(fill="x")
        ttk.Button(btns, text="Re-layout", command=self.on_layout).pack(fill="x", pady=(6, 0))
        ttk.Button(btns, text="Export JSON…", command=lambda: self.on_export("json")).pack(fill="x", pady=(6, 0))
        ttk.Button(btns, text="Export DOT…", command=lambda: self.on_export("dot")).pack(fill="x", pady=(6, 0))
        ttk.Button(btns, text="Copy JSON", command=self.on_copy).pack(fill="x", pady=(6, 0))

        ttk.Separator(left).pack(fill="x", pady=12)

        ttk.Label(left, text="Stats", font=("Arial", 12, "bold")).pack(anchor="w")
        self.stats = tk.Text(left, width=34, height=16, wrap="word")
        self.stats.configure(state="disabled")
        self.stats.pack(fill="both", expand=False, pady=(6, 0))

        ttk.Label(right, text="Preview", font=("Arial", 12, "bold")).pack(anchor="w")
        self.canvas = tk.Canvas(right, background="#0b1220", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, pady=(8, 0))

        ttk.Label(self, textvariable=self.status, anchor="w").pack(fill="x", padx=12, pady=(0, 10))

    def _seed(self):
        s = self.seed.get().strip()
        if not s:
            return None
        try:
            return int(s)
        except ValueError:
            raise ValueError("Seed must be an integer (or empty).")

    def on_generate(self) -> None:
        try:
            net = generate_net(
                self.model.get(),
                nodes=int(self.nodes.get()),
                p=float(self.p.get()),
                directed=bool(self.directed.get()),
                weighted=bool(self.weighted.get()),
                seed=self._seed(),
            )
            self._net = net
            self.status.set(f"Generated {len(net.nodes)} nodes / {len(net.edges)} edges.")
            self.on_layout()
            self._update_stats()
        except Exception as e:
            messagebox.showerror("Generate failed", str(e))
            self.status.set("Error.")

    def on_layout(self) -> None:
        if not self._net:
            return
        w = max(1, self.canvas.winfo_width())
        h = max(1, self.canvas.winfo_height())
        if self.layout.get() == "random":
            self._coords = random_layout(len(self._net.nodes), w, h, seed=self._seed())
        else:
            self._coords = circular_layout(len(self._net.nodes), w, h)
        self._draw()

    def _draw(self) -> None:
        self.canvas.delete("all")
        if not self._net:
            return

        # edges
        line_color = "#94a3b8"
        for e in self._net.edges:
            x1, y1 = self._coords[e.src]
            x2, y2 = self._coords[e.dst]
            self.canvas.create_line(x1, y1, x2, y2, fill=line_color, width=1)

        # nodes
        for n in self._net.nodes:
            x, y = self._coords[n.id]
            r = 10
            self.canvas.create_oval(x - r, y - r, x + r, y + r, fill="#f8fafc", outline="#e2e8f0", width=1)
            self.canvas.create_text(x, y, text=str(n.id), fill="#0b1220", font=("Arial", 9, "bold"))

    def _update_stats(self) -> None:
        if not self._net:
            return
        n = len(self._net.nodes)
        m = len(self._net.edges)
        possible = n * (n - 1) if self._net.directed else n * (n - 1) / 2
        density = (m / possible) if possible else 0.0
        txt = (
            f"Model: {self.model.get()}\n"
            f"Nodes: {n}\n"
            f"Edges: {m}\n"
            f"Directed: {self._net.directed}\n"
            f"Weighted: {any(getattr(e, 'weight', None) is not None for e in self._net.edges)}\n"
            f"Density: {density:.3f}\n"
            f"Layout: {self.layout.get()}\n"
        )
        self.stats.configure(state="normal")
        self.stats.delete("1.0", "end")
        self.stats.insert("1.0", txt)
        self.stats.configure(state="disabled")

    def _json(self) -> str:
        if not self._net:
            return ""
        return dumps(self._net, indent=2)

    def on_copy(self) -> None:
        payload = self._json()
        if not payload:
            messagebox.showinfo("Nothing to copy", "Generate a network first.")
            return
        self.clipboard_clear()
        self.clipboard_append(payload)
        self.status.set("Copied JSON to clipboard.")

    def on_export(self, fmt: str) -> None:
        if not self._net:
            messagebox.showinfo("Nothing to export", "Generate a network first.")
            return
        ext = ".json" if fmt == "json" else ".dot"
        path = filedialog.asksaveasfilename(
            defaultextension=ext,
            filetypes=[("JSON", "*.json"), ("GraphViz DOT", "*.dot"), ("All files", "*.*")],
            title=f"Export as {fmt.upper()}",
        )
        if not path:
            return
        if fmt == "dot":
            payload = to_dot(self._net)
            with open(path, "w", encoding="utf-8") as f:
                f.write(payload)
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(self._json() + "\n")
        self.status.set(f"Exported {fmt.upper()} to {os.path.basename(path)}.")
