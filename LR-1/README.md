# Постановка задачи

Реализовать мини-приложение на python, с использованием фремформка tkinter для переименования файлов фотографий (PNG, JPG, JPEG) по шаблону.

# 1. Выбор методологии

Данная задача относится к категории малых прикладных систем с пользовательским интерфейсом, где важна быстрая проверка usability. Требования к приложению могут уточняться (формат имени, фильтрация файлов). Использование Tkinter предполагает итеративную настройку интерфейса.
Для реализации мини-приложения целесообразно использовать Agile-подход (итеративно-инкрементальную методологию) с элементами прототипирования графических интерфейсов.
Таким образом, применяется методология: Agile (итеративная разработка) с подходом Rapid Prototyping (быстрое создание интерфейса).

---

# 2. Декомпозиция задачи (по Agile-итерациям)

### Этап 1. Анализ и проектирование

* Формализация требований
* Определение архитектуры

### Этап 2. Реализация логики приложения

* Работа с файловой системой
* Фильтрация изображений
* Переименование файлов

### Этап 3. Разработка интерфейса

* Создание GUI (Tkinter)
* Ввод параметров пользователем

### Этап 4. Интеграция и тестирование

* Связь GUI и логики
* Проверка корректности

---

# 3. Методы, применяемые на этапах

### Этап 1: Анализ

Методы: функциональная декомпозиция и абстрагирование. Позволяют выделить входные данные (директория,
имя), процесс (итерация + переименование), выход (переименованные файлы)

### Этап 2: Реализация логики

Методы: алгоритмизация (итеративный обход файлов), фильтрация данных (по расширению), стандартизация
именования. Обеспечивают корректную обработку множества файлов и предсказуемый
результат.

### Этап 3: GUI

Методы: событийно-ориентированное программирование, прототипирование интерфейса

Так как фремфорк Tkinter работает по событийной модели и обработке действий пользователя.

### Этап 4: Тестирование

Методы: ручное тестирование (manual testing) и проверка граничных условий.

---

# 4. Реализация проекта

## 4.1. Архитектура

Используется упрощённая модель MVC:Используется упрощённая модель

* **View** — Tkinter GUI
* **Model** — работа с файлами
* **Controller** — связывает GUI и логику

---

## 4.2. Код программы

```python
import os
import tkinter as tk
from tkinter import filedialog, messagebox


# ======================
# MODEL (бизнес-логика)
# ======================
def rename_files(directory, base_name):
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
def process():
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


def browse_folder():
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
```

---

## 4.3. Документация

### Назначение:

Десктопное GUI-приложение на Python (с использованием tkinter), реализующее переименование файлов изображений (png, jpg, jpeg) в выбранной директории по шаблону:

* ```<name> <n>.<ext>```,

где:
* name — пользовательский префикс,
* n — порядковый номер (начиная с 1),
* ext — исходное расширение файла (.png, .jpg, .jpeg).


### Приложение реализовано в упрощённой MVC-парадигме

| Слой           | Компоненты                 | Ответственность                     |
| -------------- | -------------------------- | ----------------------------------- |
| **Model**      | `rename_files`             | Бизнес-логика переименования        |
| **Controller** | `process`, `browse_folder` | Обработка пользовательских действий |
| **View**       | `tkinter` UI               | Отображение интерфейса              |

### Описание бизнес-логики

```rename_files(directory: str, base_name: str) -> None```\
Переименовывает все изображения в указанной директории согласно шаблону.

Параметры:
1. directory: str
    * Абсолютный или относительный путь к директории.
2. base_name: str
    * Базовое имя для новых файлов.

Контроллер\
```process() -> None```\
Оркестрация пользовательского сценария переименования.

Логика
1. Получение данных из UI (Entry)
2. Валидация:
    * Проверка на пустые значения
3. Вызов rename_files
4. Обработка исключений:
    * Любое исключение транслируется в messagebox.showerror

```browse_folder() -> None```\
Открывает диалог выбора директории.

UI\
Основные элементы:
* Поле выбора директории
* Поле ввода базового имени
* Кнопка запуска
* Кнопка открытия диалога выбора папки


#### Пример рыботы программы:

Изображения взяты с сайта Freepik.com.

Изначальная структура директории с файлами:

* __3064.jpg__\
<img src="demo_images/pre_rename/3064.jpg" alt="Изображение до переименования" width="150"/>
    * <a href="https://www.freepik.com/free-photo/nature-journey-travel-trekking-summertime-concept-vertical-shot-pathway-park-leading-forested-area-outdoor-view-wooden-boardwalk-along-tall-pine-trees-morning-forest_11284608.htm">Image by karlyukav on Freepik</a>

* __4539.jpg__\
<img src="demo_images/pre_rename/4539.jpg" alt="Изображение до переименования" width="150"/>
    * <a href="https://www.freepik.com/free-photo/pathway-middle-green-leafed-trees-with-sun-shining-through-branches_8281186.htm">Image by wirestock on Freepik</a>

* __2148992406.jpg__\
<img src="demo_images/pre_rename/2148992406.jpg" alt="Изображение до переименования" width="150"/>
    * <a href="https://www.freepik.com/free-photo/beautiful-landscape-mother-nature_14958789.htm">Image by freepik</a>


Переименованные файлы:

* __Nature 1.jpg__\
<img src="demo_images/post_rename/Nature 1.jpg" alt="Изображение до переименования" width="150"/>

* __Nature 2.jpg__\
<img src="demo_images/post_rename/Nature 2.jpg" alt="Изображение до переименования" width="150"/>

* __Nature 3.jpg__\
<img src="demo_images/post_rename/Nature 3.jpg" alt="Изображение до переименования" width="150"/>


---

### Ограничения:

* Поддерживаются только `.png`, `.jpg`, `.jpeg`
* Возможен конфликт имён (не реализована защита)

---

# Итог

В ходе выполнения данного этапа лабораторной работы были выполнены следующие шаги:

* Применена **Agile-методология** с итеративной декомпозицией
* Использованы методы:
  * функциональной декомпозиции
  * алгоритмизации
  * событийного программирования
* Реализовано работоспособное приложение с разделением ответственности (MVC-подобный подход)
