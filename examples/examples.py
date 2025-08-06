import os

current_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_dir)

from components import PyApp, Text, Button, Input, WidgetWrapper

app = PyApp("My App", (800, 600), False, "tokyonight", "icon.png")

input_field = Input("Enter your name", False)

text_widget = Text("Welcome!")
text_wrapper = WidgetWrapper.from_text(text_widget, size=(300, 50))

def update_text():
    text_widget.set(input_field.get())

input_cb_id = app.add_callback(lambda: None)
app.add_widget(WidgetWrapper.from_input(input_field, input_cb_id, size=(300, 40)))

button_cb_id = app.add_callback(update_text)
btn = Button("Click me!")
btn.onclicked(button_cb_id)

app.add_widget(WidgetWrapper.from_button(btn, size=(200, 40)))
app.add_widget(text_wrapper)

app.run()
