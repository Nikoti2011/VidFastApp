import tkinter as tk
import webview

def open_player():
    show_id = id_entry.get()
    season = season_entry.get()
    episode = episode_entry.get()

    url = f"https://vidfast.pro/tv/{show_id}/{season}/{episode}?autoPlay=true"

    webview.create_window(
        "VidFast Player",
        url,
        width=1280,
        height=720
    )

    webview.start()

# Main window
root = tk.Tk()
root.title("VidFast Launcher")
root.geometry("300x200")

# ID
tk.Label(root, text="Show ID").pack(pady=(10, 0))
id_entry = tk.Entry(root)
id_entry.insert(0, "breaking-bad")
id_entry.pack()

# Season
tk.Label(root, text="Season").pack(pady=(10, 0))
season_entry = tk.Entry(root)
season_entry.insert(0, "1")
season_entry.pack()

# Episode
tk.Label(root, text="Episode").pack(pady=(10, 0))
episode_entry = tk.Entry(root)
episode_entry.insert(0, "1")
episode_entry.pack()

# Open button
tk.Button(root, text="Open Player", command=open_player).pack(pady=20)

root.mainloop()