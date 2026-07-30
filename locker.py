import tkinter as tk
import hashlib

PASSWORD = "270"
attempts = 0

def check():
    global attempts
    if entry.get() == PASSWORD:
        root.destroy()
    else:
        attempts = attempts + 1
        entry.delete(0, tk.END)
        label_attempts.config(text="Попыток: " + str(3 - attempts))
        if attempts >= 3:
            root.destroy()

root = tk.Tk()
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)
root.configure(bg="black")
root.protocol("WM_DELETE_WINDOW", lambda: None)

root.bind("<Alt-KeyPress-F4>", lambda e: "break")
root.bind("<Alt-KeyPress-Tab>", lambda e: "break")
root.bind("<Escape>", lambda e: "break")
root.bind("<KeyPress-Meta_L>", lambda e: "break")
root.bind("<KeyPress-Meta_R>", lambda e: "break")

label1 = tk.Label(root, text="mellstroy virus", fg="blue", bg="black", font=("Arial", 72, "bold"))
label1.pack(pady=50)

label2 = tk.Label(root, text="зря ты качал это", fg="cyan", bg="black", font=("Arial", 36, "bold"))
label2.pack(pady=20)

entry = tk.Entry(root, font=("Consolas", 28), show="*", justify="center")
entry.pack(pady=50)
entry.focus()

label_attempts = tk.Label(root, text="Попыток: 3", fg="blue", bg="black", font=("Consolas", 28))
label_attempts.pack(pady=20)

btn = tk.Button(root, text="OK", command=check, font=("Arial", 24), bg="blue", fg="white", width=10)
btn.pack(pady=30)

root.mainloop()
