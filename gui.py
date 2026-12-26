
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from main import load_images, perform_or_operation, save_output

NAVY = "#172033"
PANEL = "#26334A"
GOLD = "#D4AF37"
WHITE = "#FFFFFF"

root = tk.Tk()
root.title("Discrete Mathematics - Bitwise OR Project")
root.geometry("1100x650")
root.minsize(950, 600)
root.configure(bg=NAVY)

try:
    image_a, image_b, matrix_a, matrix_b = load_images()

    result = perform_or_operation(matrix_a, matrix_b)

    output_path = save_output(result)

except Exception as error:
    messagebox.showerror("Project Error", str(error))
    root.destroy()
    raise SystemExit


heading = tk.Label(
    root,
    text="IMAGE CONVERSION INTO BINARY & BITWISE OR",
    font=("Arial", 20, "bold"),
    bg=NAVY,
    fg=GOLD
)
heading.pack(pady=(22, 8))


subtitle = tk.Label(
    root,
    text="Discrete Mathematics | Boolean Algebra | RGB Image Processing",
    font=("Arial", 11),
    bg=NAVY,
    fg=WHITE
)
subtitle.pack(pady=5)


operation_label = tk.Label(
    root,
    text="PERFORMED OPERATION: OR (A | B)",
    font=("Arial", 14, "bold"),
    bg=NAVY,
    fg=GOLD
)
operation_label.pack(pady=12)


image_frame = tk.Frame(root, bg=NAVY)
image_frame.pack(fill="both", expand=True, padx=20, pady=10)

for column in range(3):
    image_frame.columnconfigure(column, weight=1)


def create_panel(parent, title, column):

    box = tk.Frame(
        parent,
        bg=PANEL,
        padx=10,
        pady=12
    )

    box.grid(
        row=0,
        column=column,
        padx=10,
        pady=10,
        sticky="nsew"
    )

    tk.Label(
        box,
        text=title,
        font=("Arial", 12, "bold"),
        bg=PANEL,
        fg=GOLD
    ).pack(pady=10)

    image_label = tk.Label(
        box,
        bg=PANEL
    )

    image_label.pack(padx=5, pady=5)

    return image_label


label_a = create_panel(
    image_frame,
    "ORIGINAL IMAGE A",
    0
)

label_b = create_panel(
    image_frame,
    "ORIGINAL IMAGE B",
    1
)

label_result = create_panel(
    image_frame,
    "PROCESSED OR RESULT",
    2
)


def display_image(label, image):

    if isinstance(image, Image.Image):
        shown = image.copy()
    else:
        shown = Image.fromarray(image.astype("uint8"))

    shown = shown.resize((240, 240))

    photo = ImageTk.PhotoImage(shown)

    label.configure(image=photo)
    label.image = photo


display_image(label_a, image_a)
display_image(label_b, image_b)
display_image(label_result, result)


status = tk.Label(
    root,
    text="Bitwise OR operation completed successfully!",
    font=("Arial", 10),
    bg=NAVY,
    fg=WHITE
)

status.pack(pady=8)


def save_result_image():

    try:
        path = save_output(result)

        messagebox.showinfo(
            "Saved Successfully",
            "OR result image saved successfully!\n\n" + path
        )

    except Exception as error:

        messagebox.showerror(
            "Save Error",
            str(error)
        )


button = tk.Button(
    root,
    text="SAVE OR RESULT",
    font=("Arial", 11, "bold"),
    bg=GOLD,
    fg=NAVY,
    activebackground="#F0CC55",
    padx=18,
    pady=8,
    command=save_result_image
)

button.pack(pady=8)


footer = tk.Label(
    root,
    text="Discrete Mathematics Project | Python, Pillow & NumPy",
    font=("Arial", 9),
    bg=NAVY,
    fg="#AAB8CC"
)

footer.pack(side="bottom", pady=12)


root.mainloop()
