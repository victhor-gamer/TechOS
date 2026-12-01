#!/usr/bin/env python3
"""TechOS Help: graphical APT and Flathub game browser."""

import re
import shutil
import subprocess
import threading
import tkinter as tk
from tkinter import messagebox, ttk

FLATHUB = "https://dl.flathub.org/repo/flathub.flatpakrepo"
APP_ID_RE = re.compile(r"^[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+){2,}$")
PKG_RE = re.compile(r"^[a-z0-9][a-z0-9+.-]*$")


def run_command(args, timeout=90):
    return subprocess.run(args, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, timeout=timeout, check=False)


class TechOSHelp:
    def __init__(self, root):
        self.root = root
        self.root.title("TechOS Help — Jogos")
        self.root.geometry("860x600")
        self.root.minsize(700, 480)
        self.root.configure(bg="#f2f7fb")
        self.results = []
        self.busy = False

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#f2f7fb")
        style.configure("TLabel", background="#f2f7fb", foreground="#183247")
        style.configure("Title.TLabel", font=("Sans", 22, "bold"),
                        foreground="#b5122b", background="#f2f7fb")
        style.configure("Treeview", rowheight=29, font=("Sans", 10))
        style.configure("Treeview.Heading", font=("Sans", 10, "bold"))
        style.configure("TButton", padding=(12, 7))

        shell = ttk.Frame(root, padding=20)
        shell.pack(fill="both", expand=True)
        ttk.Label(shell, text="TechOS Help", style="Title.TLabel").pack(anchor="w")
        ttk.Label(shell, text="Pesquise jogos nos repositórios APT e no Flathub.").pack(anchor="w", pady=(2, 14))

        searchrow = ttk.Frame(shell)
        searchrow.pack(fill="x", pady=(0, 10))
        self.query = tk.StringVar()
        entry = ttk.Entry(searchrow, textvariable=self.query)
        entry.pack(side="left", fill="x", expand=True)
        entry.bind("<Return>", lambda _event: self.search())
        ttk.Button(searchrow, text="Pesquisar", command=self.search).pack(side="left", padx=(8, 0))
        ttk.Button(searchrow, text="Configurar Flatpak", command=self.setup_flatpak).pack(side="left", padx=(8, 0))

        columns = ("source", "name", "details")
        self.tree = ttk.Treeview(shell, columns=columns, show="headings", selectmode="browse")
        self.tree.heading("source", text="Origem")
        self.tree.heading("name", text="Jogo / pacote")
        self.tree.heading("details", text="Descrição / ID")
        self.tree.column("source", width=95, stretch=False)
        self.tree.column("name", width=220)
        self.tree.column("details", width=430)
        scroll = ttk.Scrollbar(shell, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="left", fill="y")

        actions = ttk.Frame(shell)
        actions.pack(fill="x", pady=(12, 0))
        ttk.Button(actions, text="Instalar selecionado", command=self.install_selected).pack(side="left")
        ttk.Button(actions, text="Jogos instalados", command=self.show_installed).pack(side="left", padx=8)
        self.status = tk.StringVar(value="Pronto. Pesquise um jogo.")
        ttk.Label(shell, textvariable=self.status).pack(anchor="w", pady=(12, 0))
        self.progress = ttk.Progressbar(shell, mode="indeterminate")
        self.progress.pack(fill="x", pady=(5, 0))

    def set_busy(self, value, message=None):
        self.busy = value
        if message:
            self.status.set(message)
        if value:
            self.progress.start(12)
        else:
            self.progress.stop()

    def background(self, task, success_message):
        if self.busy:
            return
        self.set_busy(True, "Processando…")

        def worker():
            try:
                result = task()
                self.root.after(0, lambda: self.status.set(success_message))
                return result
            except Exception as exc:
                self.root.after(0, lambda: messagebox.showerror("TechOS Help", str(exc)))
                return None
            finally:
                self.root.after(0, lambda: self.set_busy(False))

        threading.Thread(target=worker, daemon=True).start()

    def search(self):
        term = self.query.get().strip()
        if len(term) < 2:
            messagebox.showinfo("Pesquisa", "Digite pelo menos 2 caracteres.")
            return
        if self.busy:
            return
        self.tree.delete(*self.tree.get_children())
        self.results = []
        self.set_busy(True, "Pesquisando nos catálogos…")

        def worker():
            found = []
            try:
                apt = run_command(["apt-cache", "search", term], timeout=30)
                if apt.returncode == 0:
                    for line in apt.stdout.splitlines():
                        if " - " not in line:
                            continue
                        package, desc = line.split(" - ", 1)
                        package = package.strip()
                        if PKG_RE.fullmatch(package):
                            found.append(("APT", package, desc.strip(), package))
                if shutil.which("flatpak"):
                    flat = run_command(["flatpak", "search", "--columns=application,name,description", term], timeout=60)
                    if flat.returncode == 0:
                        for line in flat.stdout.splitlines():
                            parts = line.split("\t")
                            if len(parts) >= 2:
                                app_id = parts[0].strip()
                                if APP_ID_RE.fullmatch(app_id):
                                    name = parts[1].strip()
                                    desc = " ".join(parts[2:]).strip() if len(parts) > 2 else ""
                                    found.append(("Flathub", name, desc, app_id))
                self.root.after(0, lambda: self.populate(found))
            finally:
                self.root.after(0, lambda: self.set_busy(False, f"{len(found)} resultado(s)."))

        threading.Thread(target=worker, daemon=True).start()

    def populate(self, found):
        self.results = found
        for index, (source, name, desc, ident) in enumerate(found):
            self.tree.insert("", "end", iid=str(index), values=(source, name, desc or ident))

    def install_selected(self):
        selection = self.tree.selection()
        if not selection:
            messagebox.showinfo("Instalação", "Selecione um jogo na lista.")
            return
        source, name, _desc, ident = self.results[int(selection[0])]
        if not messagebox.askyesno("Confirmar instalação",
                f"Instalar {name}?\nOrigem: {source}\nIdentificador: {ident}\n\nO sistema solicitará autorização administrativa."):
            return
        if source == "APT" and not PKG_RE.fullmatch(ident):
            return
        if source == "Flathub" and not APP_ID_RE.fullmatch(ident):
            return

        def task():
            if source == "APT":
                command = ["pkexec", "apt-get", "install", "-y", ident]
            else:
                if not shutil.which("flatpak"):
                    raise RuntimeError("Flatpak não está instalado. Use Configurar Flatpak primeiro.")
                command = ["pkexec", "flatpak", "install", "--system", "-y", "flathub", ident]
            result = run_command(command, timeout=1800)
            if result.returncode != 0:
                raise RuntimeError(result.stdout[-4000:] or "A instalação falhou.")
            self.root.after(0, lambda: self.status.set(f"{name} instalado."))
        self.background(task, "Instalação concluída.")

    def setup_flatpak(self):
        if not messagebox.askyesno("Configurar Flatpak",
                "Isso pode instalar o pacote flatpak e adicionar o repositório oficial Flathub. Continuar?"):
            return

        def task():
            if not shutil.which("flatpak"):
                result = run_command(["pkexec", "apt-get", "install", "-y", "flatpak"], timeout=1200)
                if result.returncode != 0:
                    raise RuntimeError(result.stdout[-4000:] or "Não foi possível instalar Flatpak.")
            result = run_command(["pkexec", "flatpak", "remote-add", "--system", "--if-not-exists",
                                  "flathub", FLATHUB], timeout=300)
            if result.returncode != 0:
                raise RuntimeError(result.stdout[-4000:] or "Não foi possível configurar Flathub.")
        self.background(task, "Flatpak e Flathub configurados.")

    def show_installed(self):
        if not shutil.which("flatpak"):
            messagebox.showinfo("Jogos instalados", "Flatpak ainda não está instalado. Os pacotes APT podem ser consultados pelo gerenciador de pacotes.")
            return
        result = run_command(["flatpak", "list", "--app", "--columns=name,application"], timeout=30)
        if result.returncode != 0:
            messagebox.showerror("Jogos instalados", result.stdout)
            return
        window = tk.Toplevel(self.root)
        window.title("Aplicativos Flatpak instalados")
        window.geometry("620x420")
        text = tk.Text(window, wrap="none", font=("Monospace", 10))
        text.pack(fill="both", expand=True, padx=12, pady=12)
        text.insert("1.0", result.stdout or "Nenhum aplicativo Flatpak listado.")
        text.configure(state="disabled")


def main():
    root = tk.Tk()
    TechOSHelp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
