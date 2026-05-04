import tkinter as tk

FILE = "notes.txt"

def load_notes():
    try:
        with open(FILE, "r") as file:
            return file.readlines()
    except:
        return []

def save_notes(notes):
    with open(FILE, "w") as file:
        file.writelines(notes)

def refresh_notes(filter_text=""):
    listbox.delete(0, tk.END)
    for note in load_notes():
        if filter_text.lower() in note.lower():
            listbox.insert(tk.END, note.strip())

def add_note():
    note = entry.get()
    if note:
        notes = load_notes()
        notes.append(note + "\n")
        save_notes(notes)
        entry.delete(0, tk.END)
        refresh_notes()

def delete_note():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        notes = load_notes()
        notes.pop(index)
        save_notes(notes)
        refresh_notes()

def load_selected_note(event):
    selected = listbox.curselection()
    if selected:
        note = listbox.get(selected[0])
        entry.delete(0, tk.END)
        entry.insert(0, note)

def update_note():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        notes = load_notes()
        notes[index] = entry.get() + "\n"
        save_notes(notes)
        refresh_notes()

def search_notes():
    keyword = search_entry.get()
    refresh_notes(keyword)

# GUI setup
root = tk.Tk()
root.title("Advanced Note Manager")

entry = tk.Entry(root, width=40)
entry.pack(pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack()

tk.Button(btn_frame, text="Add", command=add_note).grid(row=0, column=0)
tk.Button(btn_frame, text="Update", command=update_note).grid(row=0, column=1)
tk.Button(btn_frame, text="Delete", command=delete_note).grid(row=0, column=2)

search_entry = tk.Entry(root, width=40)
search_entry.pack(pady=5)

tk.Button(root, text="Search", command=search_notes).pack()

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

listbox.bind("<<ListboxSelect>>", load_selected_note)

refresh_notes()

root.mainloop()
