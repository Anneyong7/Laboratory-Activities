import tkinter as tk
import requests


API_URL = "http://127.0.0.1:8000/api/status/"


def refresh():
    try:
        response = requests.get(API_URL, timeout=5)
        if response.status_code == 200:
            data = response.json()
            status_label.config(text=f"Status: {data['status']}")
            nodes_label.config(text=f"Active Nodes: {data['active_nodes']}")
            queue_label.config(text=f"Queue Depth: {data['queue_depth']}")
        else:
            status_label.config(text=f"Error: HTTP {response.status_code}")
            nodes_label.config(text="Active Nodes: -")
            queue_label.config(text="Queue Depth: -")
    except requests.exceptions.RequestException:
        status_label.config(text="Server unreachable")
        nodes_label.config(text="Active Nodes: -")
        queue_label.config(text="Queue Depth: -")


root = tk.Tk()
root.title("Remote Command Center")
root.geometry("320x180")

status_label = tk.Label(root, text="Status: Waiting...")
status_label.pack(pady=(16, 4))

nodes_label = tk.Label(root, text="Active Nodes: -")
nodes_label.pack(pady=4)

queue_label = tk.Label(root, text="Queue Depth: -")
queue_label.pack(pady=4)

refresh_button = tk.Button(root, text="Refresh", command=refresh)
refresh_button.pack(pady=14)

refresh()
root.mainloop()