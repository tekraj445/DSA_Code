import tkinter as tk
from tkinter import messagebox
import json
import math
import itertools
import matplotlib.pyplot as plt

# ----------------------------
# Load Tourist Spot Dataset
# ----------------------------

spots = [
{"name":"Pashupatinath Temple","lat":27.7104,"lon":85.3488,"fee":100,"tags":["culture","religious"]},
{"name":"Swayambhunath Stupa","lat":27.7149,"lon":85.2906,"fee":200,"tags":["culture","heritage"]},
{"name":"Garden of Dreams","lat":27.7125,"lon":85.3170,"fee":150,"tags":["nature","relaxation"]},
{"name":"Chandragiri Hills","lat":27.6616,"lon":85.2458,"fee":700,"tags":["nature","adventure"]},
{"name":"Kathmandu Durbar Square","lat":27.7048,"lon":85.3076,"fee":100,"tags":["culture","heritage"]}
]

# ----------------------------
# Distance Function
# ----------------------------

def distance(a,b):
    return math.sqrt((a["lat"]-b["lat"])**2 + (a["lon"]-b["lon"])**2)

# ----------------------------
# Greedy Heuristic Algorithm
# ----------------------------

def greedy_itinerary(time_limit,budget,interest):

    visited=[]
    total_cost=0
    total_time=0
    explanations=[]

    remaining=spots.copy()

    while remaining:

        best=None
        best_score=-1

        for s in remaining:

            if total_cost + s["fee"] > budget:
                continue

            interest_match = 1 if interest in s["tags"] else 0

            score = interest_match*10 - s["fee"]/100

            if score>best_score:
                best_score=score
                best=s

        if best is None:
            break

        visited.append(best)
        remaining.remove(best)

        total_cost += best["fee"]
        total_time += 1

        explanations.append(
        f"{best['name']} selected due to interest match and affordable entry fee."
        )

        if total_time>=time_limit:
            break

    return visited,total_cost,total_time,explanations

# ----------------------------
# Brute Force Solution
# ----------------------------

def brute_force(time_limit,budget):

    best_path=[]
    best_count=0

    for r in range(1,5):

        for perm in itertools.permutations(spots,r):

            cost=sum(s["fee"] for s in perm)
            time=len(perm)

            if cost<=budget and time<=time_limit:

                if len(perm)>best_count:
                    best_count=len(perm)
                    best_path=perm

    return best_path

# ----------------------------
# Plot Path Map
# ----------------------------

def plot_path(path):

    x=[p["lon"] for p in path]
    y=[p["lat"] for p in path]

    plt.plot(x,y,marker="o")
    for i,p in enumerate(path):
        plt.text(p["lon"],p["lat"],p["name"])

    plt.title("Suggested Tourist Route")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.show()

# ----------------------------
# Run Planner
# ----------------------------

def run_planner():

    try:
        time_limit=int(time_entry.get())
        budget=int(budget_entry.get())
        interest=interest_entry.get().lower()

        result=greedy_itinerary(time_limit,budget,interest)

        path,cost,time,explanations=result

        output.delete(1.0,tk.END)

        output.insert(tk.END,"Suggested Itinerary\n\n")

        for i,p in enumerate(path):
            output.insert(tk.END,f"{i+1}. {p['name']}\n")

        output.insert(tk.END,f"\nTotal Cost: {cost}\n")
        output.insert(tk.END,f"Total Time: {time} hours\n\n")

        output.insert(tk.END,"Explanation:\n")

        for e in explanations:
            output.insert(tk.END,e+"\n")

        plot_path(path)

        brute=brute_force(time_limit,budget)

        output.insert(tk.END,"\nBrute Force Result:\n")

        for p in brute:
            output.insert(tk.END,p["name"]+"\n")

    except:
        messagebox.showerror("Error","Invalid Input")

# ----------------------------
# GUI
# ----------------------------

root=tk.Tk()
root.title("Tourist Spot Optimizer")

tk.Label(root,text="Available Time (hours)").pack()
time_entry=tk.Entry(root)
time_entry.pack()

tk.Label(root,text="Budget").pack()
budget_entry=tk.Entry(root)
budget_entry.pack()

tk.Label(root,text="Interest (nature/culture/adventure)").pack()
interest_entry=tk.Entry(root)
interest_entry.pack()

tk.Button(root,text="Generate Itinerary",command=run_planner).pack()

output=tk.Text(root,height=20,width=60)
output.pack()

root.mainloop()