import os
current_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_dir)

from components import PyApp, Text

app = PyApp("Pyced Example", (800, 600), "icon.png")
app.add_widget(Text("Hello World!"))
app.add_widget(Text("Another text widget"))
app.run()
