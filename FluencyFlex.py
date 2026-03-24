import tkinter as tk
from tkinter import *   
import json

example_data = {
    "name":"gary",
    "age":"513",
    }

json.dumps(example_data)
with open("example_data.json", "w+") as e:
    e.write(json.dumps(example_data))

def writes_data(file_name,data):
    with open(file_name, "w+") as e:
        e.write(json.dumps(data))
    
writes_data("salam.json",example_data)
root = tk.Tk()

root.title("FluencyFlex")

root.mainloop()