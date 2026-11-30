import string
from math import gcd

import customtkinter as ctk

ALPHABET = string.ascii_lowercase
M = len(ALPHABET)  # 26

CIPHERS = ["Additive", "Multiplicative", "Affine"]
# Default keys: (a, b)  ->  a = multiplier, b = shift
DEFAULT_KEYS = {
    "Additive": (1, 11),
    "Multiplicative": (11, 0),
    "Affine": (11, 14),
}

def transform(text, func):
    """Apply func(index) -> new_index to every letter.
    Case is preserved; non-letters (spaces, digits, punctuation) stay as they are."""
    result = []
    for ch in text:
        idx = ALPHABET.find(ch.lower())
        if idx == -1:
            result.append(ch)
            continue
        new_ch = ALPHABET[func(idx) % M]
        result.append(new_ch.upper() if ch.isupper() else new_ch)
    return "".join(result)


def encrypt(text, cipher, a, b):
    if cipher == "Additive":
        return transform(text, lambda i: i + b)
    if cipher == "Multiplicative":
        return transform(text, lambda i: i * a)
    return transform(text, lambda i: i * a + b)  # Affine


def decrypt(text, cipher, a, b):
    a_inv = pow(a, -1, M)
    if cipher == "Additive":
        return transform(text, lambda i: i - b)
    if cipher == "Multiplicative":
        return transform(text, lambda i: i * a_inv)
    return transform(text, lambda i: (i - b) * a_inv)  # Affine

class HomePage(ctk.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master)
        ctk.CTkLabel(self, text="Cryptographic Protection Standards",
                     font=("Arial", 26, "bold")).pack(pady=(60, 30))
        ctk.CTkButton(self, text="Laboratory Work #1", height=45, width=260,
                      font=("Arial", 16, "bold"), corner_radius=32,
                      command=lambda: app.show(LabMenuPage)).pack(pady=10)


class LabMenuPage(ctk.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master)
        ctk.CTkLabel(self, text="What would you like to do?",
                     font=("Arial", 22, "bold")).pack(pady=(60, 30))
        for label, mode in (("Encrypt", "encrypt"), ("Decrypt", "decrypt")):
            ctk.CTkButton(self, text=label, height=45, width=220,
                          font=("Arial", 16, "bold"),
                          command=lambda m=mode: app.show(CipherPage, mode=m)
                          ).pack(pady=10)


class CipherPage(ctk.CTkFrame):
    def __init__(self, master, app, mode="encrypt"):
        super().__init__(master)
        self.mode = mode
        self.app = app

        verb = "encrypt" if mode == "encrypt" else "decrypt"
        ctk.CTkLabel(self, text=f"Enter your message to {verb}:",
                     font=("Arial", 16)).pack(pady=(20, 5))

        self.input_box = ctk.CTkTextbox(self, height=90, width=520)
        self.input_box.pack(pady=5)

        ctk.CTkLabel(self, text="Choose a cipher:", font=("Arial", 14)).pack(pady=(15, 5))
        self.cipher_var = ctk.StringVar(value=CIPHERS[0])
        ctk.CTkSegmentedButton(self, values=CIPHERS, variable=self.cipher_var,
                               command=self.on_cipher_change).pack(pady=5)

        keys = ctk.CTkFrame(self, fg_color="transparent")
        keys.pack(pady=10)
        self.a_label = ctk.CTkLabel(keys, text="a (multiplier):")
        self.a_entry = ctk.CTkEntry(keys, width=70)
        self.b_label = ctk.CTkLabel(keys, text="b (shift):")
        self.b_entry = ctk.CTkEntry(keys, width=70)
        self.a_label.grid(row=0, column=0, padx=(0, 5))
        self.a_entry.grid(row=0, column=1, padx=(0, 20))
        self.b_label.grid(row=0, column=2, padx=(0, 5))
        self.b_entry.grid(row=0, column=3)

        buttons = ctk.CTkFrame(self, fg_color="transparent")
        buttons.pack(pady=10)
        ctk.CTkButton(buttons, text=verb.capitalize(), width=130,
                      command=self.run).grid(row=0, column=0, padx=5)
        ctk.CTkButton(buttons, text="Copy result", width=130,
                      command=self.copy_result).grid(row=0, column=1, padx=5)
        ctk.CTkButton(buttons, text="Clear", width=130, fg_color="gray40",
                      hover_color="gray30", command=self.clear).grid(row=0, column=2, padx=5)

        self.status = ctk.CTkLabel(self, text="", text_color="#e5534b")
        self.status.pack()

        ctk.CTkLabel(self, text="Result:", font=("Arial", 14)).pack(pady=(5, 5))
        self.output_box = ctk.CTkTextbox(self, height=90, width=520)
        self.output_box.pack(pady=5)
        self.output_box.configure(state="disabled")

        self.on_cipher_change(CIPHERS[0])

    def on_cipher_change(self, cipher):
        a, b = DEFAULT_KEYS[cipher]
        self.a_entry.delete(0, "end")
        self.a_entry.insert(0, str(a))
        self.b_entry.delete(0, "end")
        self.b_entry.insert(0, str(b))

        uses_a = cipher in ("Multiplicative", "Affine")
        uses_b = cipher in ("Additive", "Affine")
        for widget, visible in ((self.a_label, uses_a), (self.a_entry, uses_a),
                                (self.b_label, uses_b), (self.b_entry, uses_b)):
            widget.grid() if visible else widget.grid_remove()
        self.status.configure(text="")

    def set_output(self, text):
        self.output_box.configure(state="normal")
        self.output_box.delete("1.0", "end")
        self.output_box.insert("1.0", text)
        self.output_box.configure(state="disabled")

    def run(self):
        cipher = self.cipher_var.get()
        try:
            a = int(self.a_entry.get()) if self.a_entry.get().strip() else 1
            b = int(self.b_entry.get()) if self.b_entry.get().strip() else 0
        except ValueError:
            self.status.configure(text="Keys must be whole numbers.")
            return

        if cipher in ("Multiplicative", "Affine") and gcd(a, M) != 1:
            self.status.configure(text=f"'a' must be coprime with {M} "
                                       f"(e.g. 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25).")
            return

        self.status.configure(text="")
        text = self.input_box.get("1.0", "end-1c")
        func = encrypt if self.mode == "encrypt" else decrypt
        self.set_output(func(text, cipher, a, b))

    def copy_result(self):
        result = self.output_box.get("1.0", "end-1c")
        if result:
            self.app.clipboard_clear()
            self.app.clipboard_append(result)

    def clear(self):
        self.input_box.delete("1.0", "end")
        self.set_output("")
        self.status.configure(text="")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        self.title("Cryptographic Protection Standards - Artur Ivanchenko (SZD-41)")
        self.geometry("800x560")
        self.minsize(640, 520)

        self.topbar = ctk.CTkFrame(self, height=45, fg_color="transparent")
        self.topbar.pack(fill="x", padx=10, pady=(10, 0))
        self.back_btn = ctk.CTkButton(self.topbar, text="← Back", width=90,
                                      command=self.go_back)
        self.page_title = ctk.CTkLabel(self.topbar, text="", font=("Arial", 14))
        self.page_title.pack(side="right")

        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True, padx=10, pady=10)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.stack = []
        self.show(HomePage)

    def show(self, page_class, **kwargs):
        page = page_class(self.container, self, **kwargs)
        page.grid(row=0, column=0, sticky="nsew")
        page.tkraise()
        self.stack.append(page)
        self.update_topbar()

    def go_back(self):
        if len(self.stack) > 1:
            self.stack.pop().destroy()
            self.stack[-1].tkraise()
            self.update_topbar()

    def update_topbar(self):
        top = self.stack[-1]
        if len(self.stack) > 1:
            self.back_btn.pack(side="left")
        else:
            self.back_btn.pack_forget()
        titles = {
            HomePage: "",
            LabMenuPage: "Laboratory Work #1",
        }
        if isinstance(top, CipherPage):
            title = "Laboratory Work #1 - " + ("Encrypt" if top.mode == "encrypt" else "Decrypt")
        else:
            title = titles.get(type(top), "")
        self.page_title.configure(text=title)


if __name__ == "__main__":
    App().mainloop()
