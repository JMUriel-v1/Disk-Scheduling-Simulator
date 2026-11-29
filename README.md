# Disk Scheduling Simulator

A simple desktop app that simulates three disk scheduling algorithms: **FCFS**, **SSTF**, and **SCAN (Elevator)**. Pick an algorithm, enter the disk details, and the app shows the order in which requests are served, how far the disk head moves at each step, and the total head movement.

Built with Python and Tkinter (ttk).

\---

## Features

* Choose an algorithm from a drop-down menu, with a short description of how it works
* Enter your own head position, request queue, disk range, and SCAN direction
* Input validation with clear error messages
* Result window with the service sequence, a step-by-step movement table, and the total head movement in cylinders
* No extra libraries to install

\---

## Requirements

* **Python 3.8 or newer**
* **Tkinter** (included with the standard Python installer on Windows and macOS)

On some Linux systems, Tkinter must be installed separately:

```bash
sudo apt install python3-tk
```

\---

## How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python main\_gui.py
```

On some systems you may need to use `python3 main\_gui.py` instead.

\---

## How to Use

1. **Select an algorithm.** Open the drop-down on the start screen and pick FCFS, SSTF, or SCAN. A description appears below it. Press **Continue**.
2. **Enter the values.** Fill in the fields (see the table below). If you chose SCAN, also pick the initial direction.
3. **Press Run.** A result window opens with the full results.
4. **Close the result window** (X) to go back and try different values, or press **Choose another algorithm** to return to the start screen.

### Input fields

|Field|Description|Example|
|-|-|-|
|Initial head position|The cylinder where the disk head starts|`53`|
|Request queue|Cylinder numbers to be served, separated by commas|`98, 183, 37, 122, 14, 124, 65, 67`|
|Disk minimum cylinder|The lowest cylinder on the disk|`0`|
|Disk maximum cylinder|The highest cylinder on the disk|`199`|
|Initial direction|SCAN only: `up` (toward the maximum) or `down` (toward the minimum)|`up`|

### Input rules

* All values must be **whole numbers** (no letters, symbols, or decimals).
* The request queue cannot be empty.
* The disk minimum must be less than the disk maximum.
* The initial head and every request must be within the disk minimum and maximum.
* Duplicate requests are allowed. Each one is served separately.

If something is wrong, a red message explains what to fix.

\---

## The Algorithms

**FCFS (First Come, First Served)**
Serves requests in the exact order they were entered.

**SSTF (Shortest Seek Time First)**
Always serves the unserved request closest to the current head position. If two requests are equally close, the lower cylinder is served first.

**SCAN (Elevator)**
The head moves in the chosen direction, serving requests along the way, until it reaches the end of the disk (the minimum or maximum cylinder). It then reverses and serves the remaining requests. The trip to the disk end is counted in the total head movement.

In every algorithm, the movement at each step is the absolute difference between the previous and next cylinder, and the total is the sum of all movements.

\---

## Example

**Input:** head = `53`, queue = `98, 183, 37, 122, 14, 124, 65, 67`, disk = `0` to `199`

|Algorithm|Service sequence|Total head movement|
|-|-|-|
|FCFS|98, 183, 37, 122, 14, 124, 65, 67|640|
|SSTF|65, 67, 37, 14, 98, 122, 124, 183|236|
|SCAN (up)|65, 67, 98, 122, 124, 183, then 37, 14|331|
|SCAN (down)|37, 14, then 65, 67, 98, 122, 124, 183|236|

For SCAN, the head also travels to the disk end (cylinder 199 when going up, cylinder 0 when going down) before reversing. The result window shows this in the full path.

\---

## Project Structure

```
disk\_scheduling/
├── main\_gui.py          # The GUI (run this file)
├── input\_validator.py   # Reads and validates the user's input
├── fcfs\_sstf.py         # FCFS and SSTF algorithms
├── scan\_compare.py      # SCAN algorithm
└── README.md
```

All files must stay in the same folder.

\---

## Troubleshooting

|Problem|Fix|
|-|-|
|`No module named 'tkinter'`|Install Tkinter (see Requirements above)|
|`python` is not recognized|Try `python3`, or reinstall Python and tick "Add Python to PATH"|
|`No module named 'input\_validator'`|Make sure all four `.py` files are in the same folder, and run the command from that folder|

\---

## Authors

* Member 1: Castillo, J. Mark Uriel M.
* Member 2: Bolano, Jhon Rius M.
* Member 3: Costales, Jhonmarc Alexei R.
* Member 4: Flores, Airene E.

## Course / Subject

PT 101 - Platform Technology
BSIT-2111
Cortez, Joseph

