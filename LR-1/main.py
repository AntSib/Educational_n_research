import os
import tkinter as tk
from tkinter import filedialog, messagebox


# ======================
# MODEL (бизнес-логика)
# ======================
def rename_files(directory: str, base_name: str) -> None:
    valid_extensions = ('.png', '.jpg', '.jpeg')

    files = [f for f in os.listdir(directory)
             if f.lower().endswith(valid_extensions)]

    files.sort()

    for i, filename in enumerate(files, start=1):
        ext = os.path.splitext(filename)[1]
        new_name = f"{base_name} {i}{ext}"

        src = os.path.join(directory, filename)
        dst = os.path.join(directory, new_name)

        os.rename(src, dst)


# ======================
# CONTROLLER
# ======================
def process() -> None:
    directory = entry_dir.get()
    base_name = entry_name.get()

    if not directory or not base_name:
        messagebox.showerror("Ошибка", "Заполните все поля")
        return

    try:
        rename_files(directory, base_name)
        messagebox.showinfo("Успех", "Файлы успешно переименованы")
    except Exception as e:
        messagebox.showerror("Ошибка", str(e))


def browse_folder() -> None:
    folder_selected = filedialog.askdirectory()
    entry_dir.delete(0, tk.END)
    entry_dir.insert(0, folder_selected)



if __name__ == "__main__":
    # ======================
    # VIEW (GUI)
    # ======================
    root = tk.Tk()
    root.title("Переименование изображений")

    # Выбор папки
    tk.Label(root, text="Папка:").grid(row=0, column=0, padx=5, pady=5)
    entry_dir = tk.Entry(root, width=40)
    entry_dir.grid(row=0, column=1, padx=5, pady=5)

    tk.Button(root, text="Обзор", command=browse_folder)\
        .grid(row=0, column=2, padx=5)

    # Название
    tk.Label(root, text="Название:").grid(row=1, column=0, padx=5, pady=5)
    entry_name = tk.Entry(root, width=40)
    entry_name.grid(row=1, column=1, padx=5, pady=5)

    # Кнопка запуска
    tk.Button(root, text="Переименовать", command=process)\
        .grid(row=2, column=1, pady=10)

    root.mainloop()
