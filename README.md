# Flight Path Optimization System

This project implements various graph search algorithm to find optimal flight route

Algorithm analysis would be placed on report

## Project overview

The system provides an interactive command-line to query flight routes using five distinct algorithms:

1.  **A\* Search:** Goal-directed search using heuristics.
2.  **Dijkstra Search:** Standard shortest path calculation.
3.  **K-Shortest Search:** Finds the top K shortest paths.
4.  **Constrained Search:** Finds the shortest path within a specified maximum number of stops.
5.  **Batch Query Search:** Single Source to All Destinations query.

(Also BFS/DFS but we didn't put into this system becaue these two didn't work for shortest path)

## 2. Test Data Description (Fake Airport Network)

### Dataset Size and Naming

- **Dataset Size:** The system is configured to run tests on the Large dataset, which consists of approximately 500 airports (We also provied small and medium size dataset)
- **Example Codes:** ICA, ICB, ICC, IDM, IEX....
- **Connectivity:** Flight routes (edges) are generated randomly
- **Coordinates and Distances:**
  - Latitude and Longitude for all 500 airports are also randomly generated
  - Distances (weights) between airports are calculated using the Haversine formula based on these random coordinates.

```
AIRPORTS_500 = {
    "ICA": Airport("ICA", "East Creek", "OH", -95.12, 40.29),
    "ICB": Airport("ICB", "Desert Crossing", "CA", -117.89, 36.11),
    "ICC": Airport("ICC", "Star Springs", "GA", -74.12, 39.55),
    "ICD": Airport("ICD", "Star City", "TX", -93.11, 41.22),
    "ICE": Airport("ICE", "Coastal Run", "PA", -111.99, 40.55),
    "ICF": Airport("ICF", "Iron Springs", "FL", -83.55, 36.71),
    "ICG": Airport("ICG", "Golden View", "KY", -104.12, 38.01),
    "ICH": Airport("ICH", "Blue Hills", "WA", -74.88, 45.12),
    "ICI": Airport("ICI", "Central Point", "CA", -112.51, 33.79),
    "ICJ": Airport("ICJ", "North Field", "TX", -97.41, 31.81),
    "ICK": Airport("ICK", "Emerald Haven", "WA", -112.82, 44.11),
    "ICL": Airport("ICL", "Desert Landing", "FL", -81.21, 27.99),
    "ICM": Airport("ICM", "West Springs", "NY", -87.12, 42.41),
    ....
```

## 3. How to Use the System

Run the main script from your terminal:

```bash
python3 main.py
```

### 3.1 Main Menu Interaction

Upon execution, the system presents a selection menu, allowing the user to choose the desired algorithm:

```
Choose the algorithm:
  [1] A* Search
  [2] Dijkstra Search
  [3] K-Shortest Search
  [4] Constrained Search
  [5] Batch Query Search
Please input (Exit: 0):
```

### 3.2 Example Session (Constrained Search)

The following example demonstrates selecting option [4] Constrained Search:

```
Choose the algorithm:
  [1] A* Search
  [2] Dijkstra Search
  [3] K-Shortest Search
  [4] Constrained Search
  [5] Batch Query Search
Please input (Exit: 0): 4
----------------------------
--- Flight Search (Constrained Dijkstra) ---
Enter Start Airport Code: IFZ
Enter Destination Airport Code: IGI
Enter Maximum Stops: 5
Total Distance (Max Stops=5): 3186.48
Optimal Route:
IFZ -> IDC -> IJX -> IOI -> IGI

Run another search? (y/n): y
Enter Start Airport Code: IGI
Enter Destination Airport Code: IFZ
Enter Maximum Stops: 3
Total Distance (Max Stops=3): 3575.03
Optimal Route:
IFZ -> IFE -> IGI

Run another search? (y/n): n
Choose the algorithm: 
  [1] A* Search
  [2] Dijkstra Search
  [3] K-Shortest Search
  [4] Constrained Search
  [5] Batch Query Search
Please input (Exit: 0): 0
```

## 4. Algorithm Correctness Verification (Unit Testing)
Given that the performance benchmark use small, medium, large and randomly generated dataset, Unit Test were implemented to verify the fundamental correctness of the shortest path logic

The verification process is handled by the test.py class using Python's unittest module.

### How to Run Tests

```
python3 test.py
```