import tkinter as tk
from tkinter import messagebox
from railfence_cipher import RailFenceCipher

cipher = RailFenceCipher()

def encrypt():
    try:
        text = entry_plain.get()
        key = int(entry_key_encrypt.get())
        result = cipher.rail_fence_encrypt(text, key)
        result_encrypt.config(text="Encrypted: " + result)
    except:
        messagebox.showerror("Error", "Invalid input!")

def decrypt():
    try:
        text = entry_cipher.get()
        key = int(entry_key_decrypt.get())
        result = cipher.rail_fence_decrypt(text, key)
        result_decrypt.config(text="Decrypted: " + result)
    except:
        messagebox.showerror("Error", "Invalid input!")

# 🔥 Tạo cửa sổ
root = tk.Tk()
root.title("Rail Fence Cipher")
root.geometry("400x400")

# ===== ENCRYPT =====
tk.Label(root, text="ENCRYPTION", fg="blue", font=("Arial", 12, "bold")).pack(pady=5)

tk.Label(root, text="Plain Text").pack()
entry_plain = tk.Entry(root, width=40)
entry_plain.pack()

tk.Label(root, text="Key").pack()
entry_key_encrypt = tk.Entry(root, width=20)
entry_key_encrypt.pack()

tk.Button(root, text="Encrypt", bg="blue", fg="white", command=encrypt).pack(pady=5)

result_encrypt = tk.Label(root, text="", fg="green")
result_encrypt.pack()

# ===== DECRYPT =====
tk.Label(root, text="DECRYPTION", fg="blue", font=("Arial", 12, "bold")).pack(pady=10)

tk.Label(root, text="Cipher Text").pack()
entry_cipher = tk.Entry(root, width=40)
entry_cipher.pack()

tk.Label(root, text="Key").pack()
entry_key_decrypt = tk.Entry(root, width=20)
entry_key_decrypt.pack()

tk.Button(root, text="Decrypt", bg="green", fg="white", command=decrypt).pack(pady=5)

result_decrypt = tk.Label(root, text="", fg="purple")
result_decrypt.pack()

# 🔥 chạy app
root.mainloop()