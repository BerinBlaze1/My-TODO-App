import Functions
import FreeSimpleGUI as g
import time

g.theme("LightBrown1")

clock = g.Text("", key='clock')

label = g.Text("Type to manage todos.")

input_box = g.InputText(tooltip="Enter todo", key='todo')
todo = input_box

add_button = g.Button("Add")

list_box = g.Listbox(values=Functions.get_todos(), key="todos",
                     enable_events=True, size=[45, 10])
edit_button = g.Button("Edit")

complete_button = g.Button("Complete")

exit_button = g.Button("Exit")

window = g.Window('My Todo App', layout=[[label, clock], [add_button, input_box],
                [edit_button, complete_button, list_box], [exit_button]],
                font=("Helvetica", 20))

while True:
    event, values = window.read(timeout=1000)
    window['clock'].update(value=time.strftime('%b %d, %Y:%H:%M:%S'))
    match event:
        case "Add":
            todos = Functions.get_todos()
            new_todo = values['todo'] + "\n"
            todos.append(new_todo)
            Functions.write_todos(todos)
            window['todos'].update(values=todos)

        case "Edit":
             try:
                todo_edit = values['todos'][0]
                new_todo = values['todo'] + "\n"

                todos = Functions.get_todos()
                index = todos.index(todo_edit)
                todos[index] = new_todo
                Functions.write_todos(todos)
                window['todos'].update(values=todos)
             except IndexError:
                g.popup("Please select a todo to edit.", font=("Helvetica", 20))

        case "todos":
            window['todo'].update(value=values['todos'][0])

        case "Complete":
            try:
                todo_complete = values['todos'][0]
                todos = Functions.get_todos()
                todos.remove(todo_complete)
                Functions.write_todos(todos)
                window['todos'].update(values=todos)
                window['todo'].update(value="")
            except IndexError:
                g.popup("Please select a todo to complete.", font=("Helvetica", 20))

        case "Exit":
            break

        case g.WIN_CLOSED:
            break
window.close()