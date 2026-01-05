import os
import time
import random
import threading
import tkinter as tk
from tkinter import ttk

# ---------- FILES ----------
FILES = ["roblox_core.bin", "rbx_network.dat", "rbx_memory.dll"]

def create_files():
    os.makedirs("bin", exist_ok=True)
    for f in FILES:
        path = os.path.join("bin", f)
        if not os.path.exists(path):
            open(path, "w").close()

# ---------- FAKE ADS ----------
AD_TEXTS = [
    "🔥 FREE ROBUX BOOSTER 🔥",
    "🎁 10.000 ROBUX JETZT!",
    "💎 PREMIUM ROBUX UNLOCK",
    "⚡ ROBUX x2 EVENT ⚡",
    "🚀 INSTANT ROBUX CLAIM"
]

def spawn_ad():
    ad = tk.Toplevel(root)
    ad.title("Werbung")
    ad.geometry("260x140+{}+{}".format(
        random.randint(50, 500), random.randint(50, 400)
    ))
    ad.configure(bg=random.choice(["#ff2fb3", "#00ff9c", "#3f8cff"]))
    ad.resizable(False, False)

    tk.Label(
        ad,
        text=random.choice(AD_TEXTS),
        font=("Arial Black", 12),
        fg="white",
        bg=ad["bg"],
        wraplength=220,
        justify="center"
    ).pack(expand=True, pady=15)

    tk.Button(
        ad,
        text="OK",
        command=ad.destroy,
        bg="white",
        fg="black"
    ).pack(pady=5)

    # auto-close nach ein paar Sekunden
    ad.after(random.randint(2500, 5000), ad.destroy)

def ad_loop():
    while loading_running:
        time.sleep(random.randint(3, 7))
        root.after(0, spawn_ad)

# ---------- GUI ----------
root = tk.Tk()
root.title("FREE ROBUX GENERATOR")
root.geometry("460x340")
root.configure(bg="#ff2fb3")
root.resizable(False, False)

tk.Label(
    root, text="FREE ROBUX GENERATOR",
    font=("Arial Black", 20),
    bg="#ff2fb3", fg="white"
).pack(pady=10)

frame = tk.Frame(root, bg="#ff2fb3")
frame.pack(pady=5)

tk.Label(frame, text="Roblox Username", bg="#ff2fb3", fg="white").grid(row=0, column=0, sticky="w")
username = tk.Entry(frame, width=35)
username.grid(row=1, column=0, pady=4)

tk.Label(frame, text="Robux Amount", bg="#ff2fb3", fg="white").grid(row=2, column=0, sticky="w")
robux = tk.Entry(frame, width=35)
robux.grid(row=3, column=0, pady=4)

status = tk.StringVar(value="Bereit.")
tk.Label(root, textvariable=status, bg="#ff2fb3", fg="white").pack(pady=5)

pb = ttk.Progressbar(root, length=360, mode="determinate")
pb.pack(pady=6)

loading_running = False

def start_prank():
    global loading_running
    btn.config(state="disabled")
    create_files()
    loading_running = True

    msgs = [
        "Verbinde mit Roblox Servern…",
        "Synchronisiere Account…",
        "Validiere Robux Anfrage…",
        "Überprüfe Speicher…",
        "Finalisiere…"
    ]

    # Ads starten
    threading.Thread(target=ad_loop, daemon=True).start()

    def run():
        pb["value"] = 0
        for i in range(120):
            time.sleep(1)
            pb["value"] += 100 / 120
            status.set(msgs[i % len(msgs)])
            root.update_idletasks()

        # Ende
        status.set("Geh arbeiten.")
        loading_running = False

    threading.Thread(target=run, daemon=True).start()

btn = tk.Button(
    root, text="GENERATE",
    font=("Arial Black", 14),
    bg="#00ff9c", fg="black",
    command=start_prank
)
btn.pack(pady=12)

root.mainloop()
