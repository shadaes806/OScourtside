import tkinter as tk
from tkinter import ttk

#main window

root = tk.Tk()
root.title("Courtside OS | CPU scheduling simulator")
root.geometry("850x8500")
root.configure(bg="pink")
root.resizable(True, True)


# -----------------------------
# Scrollable Main Window
# -----------------------------

scroll_container = tk.Frame(root)
scroll_container.pack(fill="both", expand=True)

scroll_canvas = tk.Canvas(
    scroll_container,
    bg="#E9EDF0",
    highlightthickness=0
)
scrollbar = ttk.Scrollbar(
    scroll_container,
    orient="vertical",
    command=scroll_canvas.yview
)

scroll_canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
scroll_canvas.pack(side="left", fill="both", expand=True)

content_frame = tk.Frame(scroll_canvas)
canvas_window = scroll_canvas.create_window(
    (0, 0),
    window=content_frame,
    anchor="nw"
)

def update_scroll_region(event=None):
    scroll_canvas.configure(
        scrollregion=scroll_canvas.bbox("all")
    )

def resize_content_frame(event):
    scroll_canvas.itemconfigure(
        canvas_window,
        width=event.width
    )

content_frame.bind("<Configure>", update_scroll_region)
scroll_canvas.bind("<Configure>", resize_content_frame)

# Mouse-wheel scrolling (Windows / Mac)
def scroll_with_mousewheel(event):
    scroll_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

root.bind_all("<MouseWheel>", scroll_with_mousewheel)

# Mouse-wheel scrolling (Linux)
root.bind_all(
    "<Button-4>",
    lambda event: scroll_canvas.yview_scroll(-1, "units")
)
root.bind_all(
    "<Button-5>",
    lambda event: scroll_canvas.yview_scroll(1, "units")
)

#Header
title = tk.Label(content_frame, text=" 🏀 FULL COURT SCHEDULER 🏀", font=("Arial", 26, "bold"), fg="#E3173E" , bg="#E9EDF0")
title.pack()

title = tk.Label(content_frame, text="WHERE BASKETBALL MEETS CPU SCHEDULING", font=("Arial", 15, "bold"), fg="#E3173E" , bg="#E9EDF0")
title.pack()


columns = ( "Process ID","Basketball Action","Arrival Time","Burst Time", "Priority","State")



# Style the tables
style = ttk.Style()
style.theme_use("alt")

style.configure(
    "Treeview",
    background="#FFFFFF",
    foreground="#4891CE",
    rowheight=32,
    font=("Arial", 11, "bold")
)

style.configure(
    "Treeview.Heading",
    background="#E3173E",
    foreground="white",
    font=("Arial", 11, "bold"),
    padding=6
)

style.map(
    "Treeview",
    background=[("selected", "#4891CE")],
    foreground=[("selected", "white")]
)


process_table = ttk.Treeview(content_frame,  columns=columns,  show="headings", height=3)


# Set the heading and width of each column
for column in columns:
    process_table.heading("Priority", text="Priority")
    process_table.column("Priority", width=80, anchor="center")
    process_table.heading(column, text=column)
    process_table.column(column, width=160, anchor="center")




# 5. Add sample processes

# Store processes that the user adds
processes = []
process_priorities = {}
gantt_data = []
next_process_id = 1


# Input section
input_frame = tk.Frame(content_frame)
input_frame.pack(pady=10)

# Basketball action dropdown
action_label = tk.Label(
    input_frame,
    text="Basketball Action:",
    fg="#4891CE",
    font=("Times New Roman", 15, "bold")
)
action_label.grid(row=0, column=0, padx=5, pady=5)

action_choice = ttk.Combobox(
    input_frame,
    values=[
        "Passing 🏀",
        "Shooting ⛹️‍♀️",
        "Defending ⛹️‍♀️",
        "Rebounding 🏀",
        "Stealing 🏀",
        "Blocking 🏀",
        "Pick & Roll 🏀",
        "Fast Break ⚡",
        "Isolation 🏀",
        "Zone Defense 🏀"
    ],
    state="readonly",
    width=22
)
action_choice.grid(row=0, column=1, padx=5, pady=5)
action_choice.set("Passing 🏀")

# Arrival time
tk.Label(
    input_frame,
    text="Arrival Time:",

    fg="#4891CE",
    font=("Times New Roman", 15, "bold")
).grid(row=0, column=2, padx=5, pady=5)

arrival_entry = tk.Entry(input_frame, width=8)
arrival_entry.grid(row=0, column=3, padx=5, pady=5)
arrival_entry.insert(0, "0")

# Burst time
tk.Label(
    input_frame,
    text="Burst Time:",

    fg="#4891CE",
    font=("Times New Roman",15, "bold")
).grid(row=0, column=4, padx=5, pady=5)

burst_entry = tk.Entry(input_frame, width=8)
burst_entry.grid(row=0, column=5, padx=5, pady=5)
burst_entry.insert(0, "3")

# Priority
tk.Label(
    input_frame,
    text="Priority:",

fg = "#4891CE",
font = ("Times New Roman", 15, "bold")
).grid(row=0, column=6, padx=5, pady=5)

priority_entry = tk.Entry(input_frame, width=8)
priority_entry.grid(row=0, column=7, padx=5, pady=5)
priority_entry.insert(0, "1")




# Function to add a process
def add_process():
    global next_process_id

    action = action_choice.get()

    try:
        arrival_time = int(arrival_entry.get())
        burst_time = int(burst_entry.get())
        priority = int(priority_entry.get())

    except ValueError:
        message_label.config(
            text="Please enter whole numbers for the times and priority.",
            fg="red"
        )
        return

    if arrival_time < 0 or burst_time <= 0 or priority <= 0:
        message_label.config(
            text="Arrival must be 0 or greater. Burst and priority must be greater than 0.",
            fg="red"
        )
        return

    process_id = f"P{next_process_id}"

    process = (
        process_id,
        action,
        arrival_time,
        burst_time,
        "Ready"
    )

    processes.append(process)
    process_priorities[process_id] = priority

    process_table.insert(
        "",
        "end",
        values=(
            process_id,
            action,
            arrival_time,
            burst_time,
            priority,
            "Ready"
        )
    )

    next_process_id += 1

    message_label.config(
        text=f"{process_id} ({action}) added successfully!",
        fg="green"
    )

    arrival_entry.delete(0, tk.END)
    arrival_entry.insert(0, "0")

    burst_entry.delete(0, tk.END)
    burst_entry.insert(0, "3")

    priority_entry.delete(0, tk.END)
    priority_entry.insert(0, "1")


# Add Process button
add_button = tk.Button(
    content_frame,
    text="Add Process +",
    command=add_process,
    bg="#C65322",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=12,
    pady=5
)

add_button.pack(pady=5)


# Status message
message_label = tk.Label(
    content_frame,
    text="Add a basketball process to get started.",
    font=("Arial", 10, "bold"),
    bg="#E9EDF0",
    fg="#363A37"
)

message_label.pack(pady=5)

process_table.pack(padx=10, pady=25, fill="x")

# -----------------------------
# Draw the Gantt Chart
# -----------------------------

def draw_gantt_chart():

    # Clear the previous chart
    gantt_canvas.delete("all")

    # Check whether there is anything to display
    if not gantt_data:
        return

    # Chart dimensions
    chart_width = 920
    left_margin = 40

    # Find the total time needed
    total_time = max(end for process_id, start, end in gantt_data)

    if total_time <= 0:
        return

    # Calculate how wide each unit of time should be
    scale = chart_width / total_time

    # Position of the process blocks
    top = 30
    bottom = 70

    # Colors for the basketball processes
    colors = {
        "P1": "#3876A8",
        "P2": "#D97932",
        "P3": "#398568",
        "P4": "#9874B5",
        "P5": "#C65322",
        "P6": "#555555"
    }

    previous_end = 0

    # Match each process ID with its basketball action
    action_names = {
        process[0]: process[1]
        for process in processes
    }

    # Draw each process
    for process_id, start, end in gantt_data:

        # Draw an idle block if the CPU was waiting
        if start > previous_end:
            idle_start = left_margin + previous_end * scale
            idle_end = left_margin + start * scale

            gantt_canvas.create_rectangle(
                idle_start, top,
                idle_end, bottom,
                fill="#BBBBBB",
                outline="black"
            )

            gantt_canvas.create_text(
                (idle_start + idle_end) / 2,
                (top + bottom) / 2,
                text="Idle"
            )

        # Calculate the block's position
        x1 = left_margin + start * scale
        x2 = left_margin + end * scale

        # Draw the process block
        gantt_canvas.create_rectangle(
            x1, top,
            x2, bottom,
            fill=colors.get(process_id, "#777777"),
            outline="black"
        )

        # Display the process ID inside the block
        gantt_canvas.create_text(
            (x1 + x2) / 2,
            (top + bottom) / 2,
            text=action_names[process_id],
            fill="white",
            font=("Arial", 8, "bold")
        )

        # Display the start time
        gantt_canvas.create_text(
            x1,
            88,
            text=str(start),
            anchor="n",
            font=("Arial", 9)
        )

        previous_end = end

    # Display the final completion time
    final_x = left_margin + total_time * scale

    gantt_canvas.create_text(
        final_x,
        88,
        text=str(total_time),
        anchor="n",
        font=("Arial", 9)
    )
# -----------------------------
# FCFS Scheduling Algorithm
# -----------------------------

def run_fcfs():

    # Check whether processes have been added
    if len(processes) == 0:
        message_label.config(
            text="Please add some processes first!",
            fg="red"
        )
        return

    # Clear previous results
    for item in result_table.get_children():
        result_table.delete(item)

    # Clear previous Gantt chart data
    gantt_data.clear()
    gantt_canvas.delete("all")


    # Sort processes by arrival time
    sorted_processes = sorted(
        processes,
        key=lambda process: process[2]
    )

    current_time = 0

    total_waiting = 0
    total_turnaround = 0

    # Process each basketball action
    for process in sorted_processes:

        process_id = process[0]
        action = process[1]
        arrival_time = process[2]
        burst_time = process[3]

        # Determine when the process starts
        start_time = max(current_time, arrival_time)

        # Determine when the process finishes
        completion_time = start_time + burst_time

        # Save this process's execution times for the Gantt chart
        gantt_data.append((process_id, start_time, completion_time))

        # Calculate waiting and turnaround time
        waiting_time = start_time - arrival_time
        turnaround_time = completion_time - arrival_time

        # Add results to the table
        result_table.insert(
            "",
            "end",
            values=(
                process_id,
                action,
                arrival_time,
                burst_time,
                start_time,
                completion_time,
                waiting_time,
                turnaround_time
            )
        )

        total_waiting += waiting_time
        total_turnaround += turnaround_time

        # Update the CPU's current time
        current_time = completion_time

    # Draw the Gantt chart
    draw_gantt_chart()

    # Calculate averages
    average_waiting = total_waiting / len(processes)
    average_turnaround = total_turnaround / len(processes)

    message_label.config(
        text=(
            f"FCFS completed! Average Waiting Time: "
            f"{average_waiting:.2f} | Average Turnaround Time: "
            f"{average_turnaround:.2f}"
        ),
        fg="green"
    )




# -----------------------------
# SJF Scheduling Algorithm
# -----------------------------

def run_sjf():

    # Check whether processes have been added
    if len(processes) == 0:
        message_label.config(
            text="Please add some processes first!",
            fg="red"
        )
        return

    # Clear previous results
    for item in result_table.get_children():
        result_table.delete(item)

    gantt_data.clear()
    gantt_canvas.delete("all")


    # Make a copy of the processes
    remaining_processes = processes.copy()

    current_time = 0

    total_waiting = 0
    total_turnaround = 0

    # Continue until every process has run
    while remaining_processes:

        # Find processes that have arrived
        available_processes = [
            process for process in remaining_processes
            if process[2] <= current_time
        ]

        # If no process is available, move time forward
        if not available_processes:
            current_time = min(
                process[2] for process in remaining_processes
            )

            available_processes = [
                process for process in remaining_processes
                if process[2] <= current_time
            ]

        # Choose the available process with the shortest burst
        selected_process = min(
            available_processes,
            key=lambda process: (
                process[3],
                process[2],
                processes.index(process)
            )
        )

        # Get process information
        process_id = selected_process[0]
        action = selected_process[1]
        arrival_time = selected_process[2]
        burst_time = selected_process[3]

        # Calculate scheduling times
        start_time = current_time
        completion_time = start_time + burst_time

        gantt_data.append((process_id, start_time, completion_time))

        waiting_time = start_time - arrival_time
        turnaround_time = completion_time - arrival_time

        # Display the results
        result_table.insert(
            "",
            "end",
            values=(
                process_id,
                action,
                arrival_time,
                burst_time,
                start_time,
                completion_time,
                waiting_time,
                turnaround_time
            )
        )

        # Update totals
        total_waiting += waiting_time
        total_turnaround += turnaround_time

        # Move CPU time forward
        current_time = completion_time

        # Remove the completed process
        remaining_processes.remove(selected_process)

    draw_gantt_chart()
    # Calculate averages
    average_waiting = total_waiting / len(processes)
    average_turnaround = total_turnaround / len(processes)

    message_label.config(
        text=(
            f"SJF completed! Average Waiting Time: "
            f"{average_waiting:.2f} | Average Turnaround Time: "
            f"{average_turnaround:.2f}"
        ),
        fg="green"
    )





def run_round_robin():

    # Check whether processes have been added
    if len(processes) == 0:
        message_label.config(
            text="Please add some processes first!",
            fg="red"
        )
        return

    # Get the time quantum
    try:
        quantum = int(quantum_entry.get())

        if quantum <= 0:
            message_label.config(
                text="Time quantum must be greater than 0!",
                fg="red"
            )
            return

    except ValueError:
        message_label.config(
            text="Please enter a valid time quantum!",
            fg="red"
        )
        return

    # Clear previous results
    for item in result_table.get_children():
        result_table.delete(item)

    gantt_data.clear()
    gantt_canvas.delete("all")


    # Sort processes by arrival time
    sorted_processes = sorted(processes, key=lambda p: p[2])

    # Track remaining burst time for each process
    remaining_times = {
        process[0]: process[3] for process in sorted_processes
    }

    # Store process information
    process_info = {
        process[0]: process for process in sorted_processes
    }

    first_start_times = {}
    completion_times = {}

    ready_queue = []
    current_time = 0
    next_process = 0

    # Continue until all processes finish
    while next_process < len(sorted_processes) or ready_queue:

        # Add processes that have arrived
        while (
            next_process < len(sorted_processes)
            and sorted_processes[next_process][2] <= current_time
        ):
            ready_queue.append(
                sorted_processes[next_process][0]
            )
            next_process += 1

        # If nobody is ready, move time forward
        if not ready_queue:
            current_time = sorted_processes[next_process][2]
            continue

        # Select the first process in the queue
        process_id = ready_queue.pop(0)
        process = process_info[process_id]

        # Record the first time the process starts
        if process_id not in first_start_times:
            first_start_times[process_id] = current_time

        # Run the process for the quantum or remaining time
        run_time = min(quantum, remaining_times[process_id])

        # Save when this time slice starts
        slice_start = current_time

        # Run the process
        current_time += run_time
        remaining_times[process_id] -= run_time

        # Save this time slice for the Gantt chart
        gantt_data.append((process_id, slice_start, current_time))

        # Add newly arrived processes to the queue
        while (
            next_process < len(sorted_processes)
            and sorted_processes[next_process][2] <= current_time
        ):
            ready_queue.append(
                sorted_processes[next_process][0]
            )
            next_process += 1

        # Check whether the process is finished
        if remaining_times[process_id] > 0:
            ready_queue.append(process_id)
        else:
            completion_times[process_id] = current_time

    # Calculate and display results
    total_waiting = 0
    total_turnaround = 0

    for process in sorted_processes:
        process_id, action, arrival, burst, state = process

        start = first_start_times[process_id]
        completion = completion_times[process_id]

        turnaround = completion - arrival
        waiting = turnaround - burst

        total_waiting += waiting
        total_turnaround += turnaround

        result_table.insert(
            "",
            "end",
            values=(
                process_id,
                action,
                arrival,
                burst,
                start,
                completion,
                waiting,
                turnaround
            )
        )

    draw_gantt_chart()
    # Calculate averages
    average_waiting = total_waiting / len(processes)
    average_turnaround = total_turnaround / len(processes)

    message_label.config(
        text=(
            f"Round Robin Complete! "
            f"Average Waiting Time: {average_waiting:.2f} | "
            f"Average Turnaround Time: {average_turnaround:.2f}"
        ),
        fg="green"
    )


# -----------------------------
# Priority Scheduling Algorithm
# -----------------------------

def run_priority():

    # Check whether processes have been added
    if len(processes) == 0:
        message_label.config(
            text="Please add some processes first!",
            fg="red"
        )
        return

    # Clear previous results
    for item in result_table.get_children():
        result_table.delete(item)

    # Clear previous Gantt chart data
    gantt_data.clear()
    gantt_canvas.delete("all")

    # Make a copy of the processes
    remaining_processes = processes.copy()

    current_time = 0

    total_waiting = 0
    total_turnaround = 0

    # Continue until every process has run
    while remaining_processes:

        # Find processes that have arrived
        available_processes = [
            process for process in remaining_processes
            if process[2] <= current_time
        ]

        # If no process is available, move time forward
        if not available_processes:
            current_time = min(
                process[2] for process in remaining_processes
            )

            available_processes = [
                process for process in remaining_processes
                if process[2] <= current_time
            ]

        # Choose the process with the highest priority
        # A smaller priority number means higher priority
        selected_process = min(
            available_processes,
            key=lambda process: (
                process_priorities[process[0]],
                process[2],
                processes.index(process)
            )
        )

        # Get process information
        process_id = selected_process[0]
        action = selected_process[1]
        arrival_time = selected_process[2]
        burst_time = selected_process[3]

        # Calculate scheduling times
        start_time = current_time
        completion_time = start_time + burst_time

        # Save execution times for the Gantt chart
        gantt_data.append(
            (process_id, start_time, completion_time)
        )

        # Calculate waiting and turnaround time
        waiting_time = start_time - arrival_time
        turnaround_time = completion_time - arrival_time

        # Display the results
        result_table.insert(
            "",
            "end",
            values=(
                process_id,
                action,
                arrival_time,
                burst_time,
                start_time,
                completion_time,
                waiting_time,
                turnaround_time
            )
        )

        # Update totals
        total_waiting += waiting_time
        total_turnaround += turnaround_time

        # Move CPU time forward
        current_time = completion_time

        # Remove the completed process
        remaining_processes.remove(selected_process)

    # Draw the Gantt chart
    draw_gantt_chart()

    # Calculate averages
    average_waiting = total_waiting / len(processes)
    average_turnaround = total_turnaround / len(processes)

    # Display completion message
    message_label.config(
        text=(
            f"Priority Scheduling Complete! "
            f"Average Waiting Time: {average_waiting:.2f} | "
            f"Average Turnaround Time: {average_turnaround:.2f}"
        ),
        fg="green"
    )


# -----------------------------
# Round Robin Time Quantum
# -----------------------------

quantum_frame = tk.Frame(content_frame, bg="#F4F1EA")
quantum_frame.pack(pady=10)

quantum_label = tk.Label(
    quantum_frame,
    text="Shot Clock / Time Quantum:",
    bg="#F4F1EA",
    font=("Arial", 11, "bold")
)
quantum_label.grid(row=0, column=0, padx=5)

quantum_entry = tk.Entry(
    quantum_frame,
    width=8,
    font=("Arial", 11)
)
quantum_entry.grid(row=0, column=1, padx=5)

quantum_entry.insert(0, "2")


# -----------------------------
# Scheduling Algorithm Buttons
# -----------------------------

button_frame = tk.Frame(content_frame, bg="#F4F1EA")
button_frame.pack(pady=15)

# FCFS Button
fcfs_button = tk.Button(
    button_frame,
    text="Run FCFS",
    command=run_fcfs,
    bg="#3876A8",
    fg="white",
    font=("Arial", 11, "bold")
)
fcfs_button.grid(row=0, column=0, padx=10)

# SJF Button
sjf_button = tk.Button(
    button_frame,
    text="Run SJF",
    command=run_sjf,
    bg="#398568",
    fg="white",
    font=("Arial", 11, "bold")
)
sjf_button.grid(row=0, column=1, padx=10)

# Round Robin Button
rr_button = tk.Button(
    button_frame,
    text="Run Round Robin",
    command=run_round_robin,
    bg="#D97932",
    fg="white",
    font=("Arial", 11, "bold")
)
rr_button.grid(row=0, column=2, padx=10)

# Priority Scheduling Button
priority_button = tk.Button(
    button_frame,
    text="Run Priority",
    command=run_priority,
    bg="#9874B5",
    fg="white",
    font=("Arial", 11, "bold")
)

priority_button.grid(row=0, column=3, padx=10)



results_title = tk.Label(content_frame,
    text="🏀 PLAY BY PLAY RESULTS 🏀 ",font=("Arial", 18, "bold"), fg="#E3173E" , bg="#E9EDF0")
results_title.pack()

#SHOW GANTT CHART
gantt_canvas = tk.Canvas(
    content_frame,
    width=1000,
    height=100,
    bg="white",
    highlightthickness=1,
    highlightbackground="#D8D2C8"
)
gantt_canvas.pack(pady=10)



result_columns = (
    "Process ID",
    "Action",
    "Arrival",
    "Burst",
    "Start",
    "Completion",
    "Waiting",
    "Turnaround"
)

result_table = ttk.Treeview(
    content_frame,
    columns=result_columns,
    show="headings",
    height=5
)

for column in result_columns:
    result_table.heading(column, text=column)
    result_table.column(column, width=105, anchor="center")

result_table.pack(padx=15, pady=5, fill="x")


# -----------------------------
# Coach's Playbook
# -----------------------------

playbook_frame = tk.LabelFrame(
    content_frame,
    text="🏀 COACH'S PLAYBOOK 🏀",
    font=("Arial", 14, "bold"),
    fg="#E3173E",
    bg="#E9EDF0",
    padx=12,
    pady=10
)
playbook_frame.pack(padx=15, pady=15, fill="x")

playbook_items = [
    ("FCFS — First Come, First Served",
     "Players take their turn in the order they arrive."),
    ("SJF — Shortest Job First",
     "Choose the available play with the shortest burst time."),
    ("Round Robin",
     "Each process gets a turn for the shot-clock time quantum."),
    ("Priority Scheduling",
     "The highest-priority process gets the ball first (smaller number = higher priority).")
]

for index, (algorithm, explanation) in enumerate(playbook_items):
    play_label = tk.Label(
        playbook_frame,
        text=f"{algorithm}\\n{explanation}",
        font=("Arial", 10),
        fg="#363A37",
        bg="#E9EDF0",
        justify="left",
        anchor="w",
        wraplength=360,
        padx=8,
        pady=6
    )
    play_label.grid(
        row=index // 2,
        column=index % 2,
        sticky="ew",
        padx=6,
        pady=4
    )

playbook_frame.columnconfigure(0, weight=1)
playbook_frame.columnconfigure(1, weight=1)


root.mainloop()
