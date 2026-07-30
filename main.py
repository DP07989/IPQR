import tkinter as tk
from tkinter import font
import QR_gen
import get_localhost
import sys
import os

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

root = tk.Tk()

root.geometry("500x650")
root.title("Local QR")
root.configure(bg="black")
root.iconbitmap(resource_path("icon.ico"))


label = tk.Label(root, text="QR code to your localhost:")
label_font = font.Font(size=20, family="Impact", slant="italic")
label.configure(background="black", foreground="white", font=label_font, pady=10)
label.pack()

local_ip = get_localhost.get_local_ip()


# --- NEW: Function to update the QR code dynamically ---
def update_qr(event=None):
    port = port_entry.get().strip()
    # If a port is provided, append it to the IP (e.g., 192.168.1.5:8080)
    full_address = f"{local_ip}:{port}" if port else local_ip

    global qr_tk_image
    qr_tk_image = QR_gen.generate_qr_code(full_address)
    image.configure(image=qr_tk_image)
    host_ip.configure(text=f'Your address: {full_address}')


qr_tk_image = QR_gen.generate_qr_code(local_ip)
image = tk.Label(root, image=qr_tk_image)
image.pack()

host_ip = tk.Label(root, text=f'Your address: {local_ip}', background="black", foreground="white", font=label_font,
                   pady=20, padx=10)
host_ip.pack()

label_port = tk.Label(root, text="Enter Port:", background="black", foreground="white", font=label_font, pady=20,
                      padx=10)
label_port.pack()

port_entry = tk.Entry(root, width=50, bg="black", fg="white")
port_entry.pack()

# --- NEW: Bind the entry field to trigger the update function on typing ---
port_entry.bind("<KeyRelease>", update_qr)



if __name__ == '__main__':
    root.mainloop()