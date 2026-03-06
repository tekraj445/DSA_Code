import tkinter as tk
from tkinter import ttk
import requests
import threading
import queue
import time
import matplotlib.pyplot as plt

API_KEY = "YOUR_API_KEY_HERE"

cities = [
    "Kathmandu",
    "Pokhara",
    "Biratnagar",
    "Nepalgunj",
    "Dhangadhi"
]

data_queue = queue.Queue()

# -------------------------
# Weather API Function
# -------------------------

def fetch_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url).json()

        temp = response["main"]["temp"]
        humidity = response["main"]["humidity"]
        pressure = response["main"]["pressure"]

        data_queue.put((city,temp,humidity,pressure))

    except:
        data_queue.put((city,"Error","Error","Error"))

# -------------------------
# Sequential Fetch
# -------------------------

def sequential_fetch():

    start = time.time()

    for city in cities:
        fetch_weather(city)

    end = time.time()

    return end-start

# -------------------------
# Multithread Fetch
# -------------------------

def threaded_fetch():

    start = time.time()

    threads=[]

    for city in cities:

        t = threading.Thread(target=fetch_weather,args=(city,))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    end = time.time()

    return end-start

# -------------------------
# Update Table
# -------------------------

def update_table():

    while not data_queue.empty():

        city,temp,hum,press = data_queue.get()

        tree.insert("",tk.END,values=(city,temp,hum,press))

# -------------------------
# Main Fetch Button
# -------------------------

def start_fetch():

    for row in tree.get_children():
        tree.delete(row)

    seq_time = sequential_fetch()
    thread_time = threaded_fetch()

    update_table()

    time_label.config(
        text=f"Sequential Time: {seq_time:.2f}s | Multithread Time: {thread_time:.2f}s"
    )

    plot_chart(seq_time,thread_time)

# -------------------------
# Chart
# -------------------------

def plot_chart(seq,thr):

    labels = ["Sequential","Multithread"]
    values = [seq,thr]

    plt.bar(labels,values)
    plt.ylabel("Time (seconds)")
    plt.title("Latency Comparison")
    plt.show()

# -------------------------
# GUI
# -------------------------

root = tk.Tk()
root.title("Multi-threaded Weather Data Collector")
root.geometry("600x400")

btn = tk.Button(root,text="Fetch Weather",command=start_fetch)
btn.pack(pady=10)

columns=("City","Temperature","Humidity","Pressure")

tree = ttk.Treeview(root,columns=columns,show="headings")

for col in columns:
    tree.heading(col,text=col)

tree.pack(fill="both",expand=True)

time_label = tk.Label(root,text="")
time_label.pack(pady=10)

root.mainloop()