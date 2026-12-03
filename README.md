# Smart-parking-system-
# 🚗 AI Smart Parking Management System (GA + A* Pathfinding)

An intelligent, automated **Smart Parking Management System** that combines **Automatic Number Plate Recognition (ANPR)**, **Per-Spot Occupancy Sensors**, **A\* (A-Star) Pathfinding**, and a **Permutation Genetic Algorithm (GA)** to eliminate parking spot conflicts, prevent full-garage gridlock, and minimize indoor driving distance.

---

## 📌 Table of Contents
- [Problem Statement](#-problem-statement)
- [System Architecture](#-system-architecture)
- [How GA + A* Prevents Spot Collisions](#-how-ga--a-prevents-spot-collisions)
- [Project Workflow](#-project-workflow)
- [Getting Started](#-getting-started)
- [Example Output](#-example-output)
- [Key Benefits](#-key-benefits)
- [Future Enhancements](#-future-enhancements)

---

## ❗ Problem Statement
Traditional single-floor and multi-floor parking facilities suffer from uncoordinated driver behavior:
1. **Uncontrolled Entry When Full:** Cars continue entering the building even when 100% of spots are occupied, causing ramp and aisle congestion.
2. **Spot Contention ("Race Conditions"):** Two drivers spot the same empty space simultaneously and rush toward it, causing sudden braking, near-misses, and aisle blockages.
3. **Greedy Local Decisions:** Each driver picks the first spot they see rather than the globally optimal spot, creating bottlenecks near entrances while leaving other zones underutilized.
4. **Wasted Time & Emissions:** Blind cruising accounts for up to **30% of indoor traffic**, wasting fuel and increasing exhaust buildup.

---

## 🏗️ System Architecture
The system transforms a passive parking facility into a self-coordinating smart environment using four integrated layers:

| Layer | Component | Role |
| :--- | :--- | :--- |
| **1. Entry Gate Control** | ANPR Camera + Live Capacity Counter + Barrier | Reads incoming license plates, checks if `Active Cars < Max Capacity`, blocks entry when full, and logs arrivals. |
| **2. Spot Sensing Layer** | Ultrasonic / Magnetic Per-Spot Sensors | Monitors every parking space in real time (`True = Empty`, `False = Occupied`). |
| **3. AI Decision Engine** | **A\* Search** + **Permutation Genetic Algorithm** | Computes shortest drivable paths via A\* and assigns every car a **strictly unique** spot via GA. |
| **4. Exit Gate & Guidance** | Exit ANPR Camera + App / LED Signage | Guides drivers to their assigned spot; scans departing plates to decrement building count (`-1`) and release capacity. |

---

## 🧠 How GA + A* Prevents Spot Collisions
Instead of letting each car greedily pick its own closest spot, the AI splits the task into **Global Resource Allocation** and **Shortest-Path Routing**:

1. **A\* (The Navigator):** Calculates the exact shortest step distance from the entry gate to every sensor-verified empty spot on the 2D grid.
2. **Genetic Algorithm (The Traffic Manager):** Evaluates all incoming cars simultaneously using **permutation chromosomes** (e.g., `[2, 0, 5, 1]`). Because every chromosome is generated and mutated without duplicate spot indices, **it is mathematically impossible for two cars to be assigned the same parking spot**.

---

## 🔄 Project Workflow
1. **Arrival & Plate Scan:** Entry ANPR camera reads the arriving car's license plate.
2. **Capacity Check:** If the building is full, the barrier stays closed (`GATE DENIED`). Otherwise, the gate opens and increments the active vehicle count.
3. **Sensor Polling:** The system queries floor sensors to collect all currently empty `(row, col)` spots.
4. **A\* Distance Calculation:** Computes the shortest obstacle-free path distance from the gate `(0, 0)` to each empty spot.
5. **GA Spot Allocation:** Evolves conflict-free assignments over 30 generations to minimize total fleet travel distance.
6. **Exit & Reset:** When a car leaves, the exit ANPR camera logs its departure, frees its spot sensor, and decrements the building occupancy counter.

---

## 🚀 Getting Started

### Prerequisites
- Python **3.8+** (Uses only Python standard libraries: `heapq` and `random`—no external packages required for the core simulation).

### Running the Simulation
1. Clone or download the repository:
   ```bash
   git clone [https://github.com/your-username/smart-parking-ga-astar.git](https://github.com/your-username/smart-parking-ga-astar.git)
   cd smart-parking-ga-astar
