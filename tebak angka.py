import tkinter as tk
import random
from tkinter import messagebox

# === Setup Awal ===
root = tk.Tk()
root.title("🎯 Game Tebak Angka")
root.geometry("400x420")
root.resizable(False, False)
root.config(bg="#f5f5f5")

# === Variabel global ===
angka_rahasia = None
kesempatan = 0
batas = 0
game_selesai = False

# === Fungsi ===
def mulai_game(level):
    global angka_rahasia, kesempatan, batas, game_selesai
    game_selesai = False

    if level == "mudah":
        batas = 10
        kesempatan = 5
    elif level == "sedang":
        batas = 50
        kesempatan = 7
    elif level == "sulit":
        batas = 100
        kesempatan = 10

    angka_rahasia = random.randint(1, batas)
    info_label.config(
        text=f"Tebak angka antara 1–{batas}. Kamu punya {kesempatan} kesempatan."
    )
    tebakan_entry.delete(0, tk.END)
    hasil_label.config(text="")
    print(f"[DEBUG] Angka rahasia: {angka_rahasia}")  # untuk debugging


def cek_tebakan():
    global kesempatan, game_selesai
    if game_selesai:
        return  # Supaya tidak bisa menebak setelah game selesai

    try:
        tebakan = int(tebakan_entry.get())
    except ValueError:
        messagebox.showwarning("Input Salah", "Masukkan angka yang valid!")
        return

    if tebakan < 1 or tebakan > batas:
        messagebox.showinfo("Batas Salah", f"Masukkan angka antara 1 dan {batas}.")
        return

    kesempatan -= 1

    if tebakan < angka_rahasia:
        hasil_label.config(text=f"🔽 Terlalu kecil! ({kesempatan} kesempatan tersisa)")
    elif tebakan > angka_rahasia:
        hasil_label.config(text=f"🔼 Terlalu besar! ({kesempatan} kesempatan tersisa)")
    else:
        hasil_label.config(text=f"🎉 Selamat! Angkanya {angka_rahasia}.")
        messagebox.showinfo("Menang!", "Kamu berhasil menebak dengan benar! 👏")
        game_selesai = True
        root.after(1000, root.destroy)  # tutup otomatis setelah 1 detik
        return

    if kesempatan <= 0:
        messagebox.showerror("Kalah!", f"Kesempatan habis! Angkanya {angka_rahasia}.")
        hasil_label.config(text=f"💀 Kamu kalah. Angka: {angka_rahasia}")
        game_selesai = True
        root.after(1000, root.destroy)  # tutup otomatis setelah 1 detik


def tutup_game():
    """Menutup jendela saat tombol Close ditekan"""
    konfirmasi = messagebox.askyesno("Keluar", "Yakin ingin menutup game?")
    if konfirmasi:
        root.destroy()


# === UI (Tampilan) ===
judul_label = tk.Label(
    root,
    text="🎯 Game Tebak Angka",
    font=("Arial", 18, "bold"),
    bg="#f5f5f5",
    fg="#333"
)
judul_label.pack(pady=10)

frame_level = tk.Frame(root, bg="#f5f5f5")
frame_level.pack(pady=5)

tk.Label(frame_level, text="Pilih Level:", bg="#f5f5f5", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
tk.Button(frame_level, text="Mudah", width=8, bg="#b4e197", command=lambda: mulai_game("mudah")).pack(side=tk.LEFT, padx=5)
tk.Button(frame_level, text="Sedang", width=8, bg="#ffe97f", command=lambda: mulai_game("sedang")).pack(side=tk.LEFT, padx=5)
tk.Button(frame_level, text="Sulit", width=8, bg="#ff7f7f", command=lambda: mulai_game("sulit")).pack(side=tk.LEFT, padx=5)

info_label = tk.Label(root, text="Pilih level untuk mulai bermain.", bg="#f5f5f5", font=("Arial", 11))
info_label.pack(pady=15)

tebakan_entry = tk.Entry(root, font=("Arial", 14), justify="center")
tebakan_entry.pack(pady=5)

tk.Button(root, text="Tebak!", font=("Arial", 12, "bold"), bg="#87CEEB", command=cek_tebakan).pack(pady=10)

hasil_label = tk.Label(root, text="", bg="#f5f5f5", font=("Arial", 12))
hasil_label.pack(pady=10)

# Tombol tutup game manual
tutup_button = tk.Button(root, text="❌ Tutup Game", bg="#ff4c4c", fg="white", font=("Arial", 11, "bold"), command=tutup_game)
tutup_button.pack(pady=15)

# === Jalankan Program ===
root.mainloop()