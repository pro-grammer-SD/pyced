import os

current_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_dir)

from components import PyApp, Text, Button, Input, WidgetWrapper

app = PyApp("My App", (800, 600), False, "icon.png")

input_field = Input("Enter your name", False)
input_cb_id = app.add_callback(lambda: print("Input changed!"))

app.add_widget(WidgetWrapper.from_input(input_field, input_cb_id, size=(300, 40)))

button_cb_id = app.add_callback(lambda: print(input_field.get()))
btn = Button("Click me!")
btn.onclicked(button_cb_id)

app.add_widget(WidgetWrapper.from_button(btn, size=(200, 40)))
app.add_widget(WidgetWrapper.from_text(Text("Welcome!"), size=(300, 50)))

app.run()
