import customtkinter as ctk
from PIL import Image

app = ctk.CTk()

icon = ctk.CTkImage(
    light_image=Image.open("assets/assistant_icon.png"),
    dark_image=Image.open("assets/assistant_icon.png"),
    size=(120, 120)
)

label = ctk.CTkLabel(app, image=icon, text="")
label.pack(pady=20)

app.mainloop()
