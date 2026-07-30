import qrcode
import tkinter as tk
from PIL import ImageTk

def generate_qr_code(string_to_turn):
    code = qrcode.make(string_to_turn)
    code = ImageTk.PhotoImage(image=code)
    return code