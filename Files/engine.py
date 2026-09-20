# engine.py
import json, ui

def select(choices):
    if len(choices) > 1:
        selection_window = ui.ctk.CTkToplevel(ui.main_window)
        selection_window.geometry("300x200")
        selection_window.title("Selection")
        selection_window.focus()

        selected_value = None
        selections = [str(x) for x in list(choices)]
        optionmenu = ui.ctk.CTkOptionMenu(selection_window, values=selections)
        optionmenu.set(selections[0])
        optionmenu.pack()

        def button_event():
            nonlocal selected_value
            chosen = optionmenu.get()
            selected_value = choices[selections.index(chosen)]
            selection_window.quit()
        button = ui.ctk.CTkButton(selection_window, text="Confirm", command=button_event)
        button.pack()

        selection_window.mainloop()
        selection_window.destroy()
    else:
        try:
            selected_value = choices[0]
        except IndexError:
            selected_value = None
    return selected_value

def write(data, names, filename):
    with open(f"JSONS/{filename}.json", "r") as file:
        whole_data = json.load(file)
    edited_data = whole_data
    for i in names[:-1]:
        edited_data = edited_data[i]
    edited_data[names[-1]] = data
    with open(f"JSONS/{filename}.json", "w") as file:
        json.dump(whole_data, file, indent=4)