# Mini Courier Planner
### Intelligent Delivery Optimization System

**Design and Analysis of Algorithms (DAA) — Capstone Project**

---

## 1. Project Overview

Mini Courier Planner is a Python-based delivery optimization system designed to improve parcel selection, vehicle capacity utilization, shortest-path calculation, and delivery route planning.

The system uses fundamental algorithms from Design and Analysis of Algorithms to solve practical courier management problems. It prioritizes parcels, selects valuable parcels within a fixed vehicle capacity, calculates shortest distances across a road network, and generates an optimized delivery route.

The project also includes performance benchmarking and graphical visualizations to demonstrate algorithm behavior and efficiency.

## 2. Project Objectives

- Prioritize parcels based on delivery priority, deadline, and value per kilogram.
- Optimize parcel selection under a limited vehicle capacity.
- Calculate shortest paths from the courier depot to delivery locations.
- Generate an initial delivery route using the Nearest Neighbour algorithm.
- Improve the initial route using the 2-Opt optimization technique.
- Analyze algorithm performance for different input sizes.
- Present results through tables, graphs, and a Jupyter Notebook.

## 3. Algorithms Implemented

| Algorithm | Application | Purpose |
|---|---|---|
| Merge Sort | Parcel Prioritization | Sorts parcels using multiple priority criteria |
| 0/1 Knapsack (Dynamic Programming) | Vehicle Optimization | Selects parcels within the available weight capacity |
| Dijkstra's Algorithm | Shortest Path | Calculates shortest distances from the depot |
| Nearest Neighbour TSP | Route Planning | Constructs an initial delivery route |
| 2-Opt Optimization | Route Improvement | Improves the initial route by reducing travel distance |

### Additional Features

- Input validation and error handling
- CSV-based dataset management
- Performance benchmarking
- Runtime comparison with Python's built-in sorting
- Road network and route visualizations
- Final delivery summary

## 4. Technology Stack

- **Programming Language:** Python
- **Data Handling:** CSV, Pandas
- **Visualization:** Matplotlib, NetworkX
- **Development Environment:** Visual Studio Code
- **Interactive Analysis:** Jupyter Notebook

## 5. Project Structure

```text
Mini-Courier-Planner_DAA/
│
├── datasets/
│   ├── parcels.csv
│   └── roads.csv
│
├── src/
│   ├── __init__.py
│   ├── sorting.py
│   ├── knapsack.py
│   ├── dijkstra.py
│   ├── tsp.py
│   ├── optimization.py
│   ├── validation.py
│   └── performance.py
│
├── images/
│   ├── screenshots/
│   ├── road_graph.png
│   ├── route_map.png
│   ├── sorting_comparison.png
│   ├── route_comparison.png
│   ├── knapsack_performance.png
│   └── dijkstra_performance.png
│
├── main.py
├── mini_courier_planner.ipynb
├── performance_results.csv
├── requirements.txt
├── README.md
│
└── test_*.py
```

## 6. Dataset Description

The project uses two CSV datasets.

### Parcels Dataset

`datasets/parcels.csv`

Contains parcel information:

- Parcel ID
- Destination
- Weight
- Value
- Priority
- Delivery deadline

### Roads Dataset

`datasets/roads.csv`

Contains road network information:

- Starting location
- Destination location
- Distance between locations

The road network is represented as an undirected weighted graph, with `D0` representing the courier depot.

## 7. System Configuration

| Parameter | Value |
|---|---:|
| Total parcels | 15 |
| Road connections | 17 |
| Depot | D0 |
| Delivery destinations | A to G |
| Vehicle capacity | 25 kg |

## 8. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Open the Project Folder

```bash
cd Mini-Courier-Planner_DAA
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 9. Running the Project

To execute the complete courier planning workflow:

```bash
python main.py
```

The program performs:

1. Input data validation
2. Parcel prioritization
3. Vehicle capacity optimization
4. Road network analysis
5. Shortest-path calculation
6. Initial delivery route generation
7. 2-Opt route optimization
8. Final delivery summary generation

## 10. Jupyter Notebook

The project also includes:

`mini_courier_planner.ipynb`

The notebook provides an interactive demonstration of the algorithms, dataset analysis, route visualizations, performance comparisons, and final project summary.

To launch Jupyter Notebook:

```bash
jupyter notebook
```

Open `mini_courier_planner.ipynb` and execute the cells using **Run All**.

## 11. Performance Analysis

Performance testing is conducted using Python's `time.perf_counter()` to measure average execution time.

The experiments include:

- Merge Sort versus Python Built-in Sort
- Nearest Neighbour TSP
- 2-Opt Route Optimization
- 0/1 Knapsack Dynamic Programming
- Dijkstra's Shortest Path Algorithm

Multiple input sizes are tested to observe how execution time changes as the input grows.

The measured results are stored in:

`performance_results.csv`

Graphical performance comparisons are included in the `images/` directory.

## 12. Sample Results

The project execution produces the following results for the supplied datasets:

| Metric | Result |
|---|---:|
| Total parcels available | 15 |
| Parcels selected | 8 |
| Unique delivery destinations | 6 |
| Vehicle capacity | 25 kg |
| Vehicle load | 25 kg |
| Selected parcel value | 870 |
| Initial route distance | 36 km |
| Optimized route distance | 33 km |
| Distance saved | 3 km |
| Route reduction | 8.33% |

**Final Optimized Route:**

`D0 → C → D → G → F → E → A → D0`

## 13. Testing and Verification

Individual test scripts are included to verify the implementation of the major algorithms and supporting components.

The project includes tests for:

- Parcel sorting
- Knapsack optimization
- Dijkstra's shortest paths
- Nearest Neighbour route generation
- 2-Opt route optimization
- Input validation
- Performance benchmarking

## 14. Limitations

- The road network uses predefined distances rather than live traffic information.
- The Nearest Neighbour algorithm provides a heuristic initial route and does not guarantee a globally optimal TSP solution.
- The 2-Opt technique improves routes through local optimization but does not guarantee a global optimum.
- Parcel and road information must be supplied through the CSV datasets.
- The current implementation models a single vehicle with a fixed capacity.

## 15. Future Enhancements

- Integration with real-world maps and traffic data.
- Support for multiple delivery vehicles.
- Dynamic parcel updates and delivery scheduling.
- User-friendly graphical interface.
- Advanced route optimization techniques.
- Real-time delivery tracking.

## 16. Conclusion

Mini Courier Planner demonstrates how algorithmic techniques can be combined to address practical courier planning challenges. By integrating sorting, dynamic programming, graph-based shortest-path computation, and route optimization, the system provides a structured approach to parcel prioritization and delivery planning.

The project also evaluates algorithm performance through runtime experiments and visual representations, connecting theoretical concepts of Design and Analysis of Algorithms with a practical application.

---

**Course:** Design and Analysis of Algorithms (DAA)  
**Project:** Mini Courier Planner  
**Project Type:** Academic Capstone Project