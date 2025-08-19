from tkinter import *
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import psutil

key = Fernet.generate_key()
cipher = Fernet(key)

def encrypt_file_gui():
    file_path = filedialog.askopenfilename(title="Select File to Encrypt")
    if file_path:
        with open(file_path, 'rb') as f:
            data = f.read()
        encrypted = cipher.encrypt(data)
        out_file = file_path + '.enc'
        with open(out_file, 'wb') as f:
            f.write(encrypted)
        messagebox.showinfo("Encryption", f"File encrypted:\n{out_file}")

def decrypt_file_gui():
    file_path = filedialog.askopenfilename(title="Select File to Decrypt")
    if file_path and file_path.endswith('.enc'):
        with open(file_path, 'rb') as f:
            data = f.read()
        decrypted = cipher.decrypt(data)
        out_file = file_path.replace('.enc', '.dec')
        with open(out_file, 'wb') as f:
            f.write(decrypted)
        messagebox.showinfo("Decryption", f"File decrypted:\n{out_file}")
    else:
        messagebox.showerror("Error", "Select a valid .enc file")

def threat_hunt_gui():
    suspicious = ['keylogger', 'pynput', 'keyboard', 'pyxhook']
    detected = []
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            pname = proc.info['name'].lower()
            if any(s in pname for s in suspicious):
                detected.append((proc.info['pid'], proc.info['name']))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    if detected:
        msg = "\n".join([f"PID {pid}: {name}" for pid, name in detected])
        messagebox.showwarning("Threat Hunting", f"Suspicious processes detected:\n{msg}")
    else:
        messagebox.showinfo("Threat Hunting", "No suspicious processes detected.")

def main_screen():
    global screen
    screen = Tk()
    screen.title("Cybersecurity Tool by Tareq")
    screen.geometry("400x300")

    Button(screen, text="File Encryption", height=2, width=25, bg="#E74502", fg="white", command=encrypt_file_gui).pack(pady=10)
    Button(screen, text="File Decryption", height=2, width=25, bg="#195B44", fg="white", command=decrypt_file_gui).pack(pady=10)
    Button(screen, text="Threat Hunting", height=2, width=25, bg="#444", fg="white", command=threat_hunt_gui).pack(pady=10)

    screen.mainloop()

main_screen()
