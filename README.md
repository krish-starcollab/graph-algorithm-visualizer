# Graph Algorithm Performance Analyzer

An interactive Streamlit-based tool for empirically benchmarking and visualizing the performance differences between shortest path algorithms: Dijkstra's algorithm implemented with an Adjacency Matrix (O(V²)) versus an Adjacency List with a Min-Heap (O((V+E) log V)), and Floyd-Warshall (O(V³)).

Built as a mini-project for the Design and Analysis of Algorithms course (B.E. Computer Science, SSN College of Engineering).

---

## Problem Statement

Theoretical complexity analysis defines asymptotic bounds but does not always reflect empirical performance in practice. This project provides a controlled environment to measure and compare the actual execution times of three shortest path algorithms across varying graph sizes and densities, illustrating the practical significance of data structure selection.

---

## Algorithms Implemented

| Algorithm | Data Structure | Time Complexity |
|---|---|---|
| Dijkstra | Adjacency Matrix (Array) | O(V²) |
| Dijkstra | Adjacency List + Min-Heap (heapq) | O((V + E) log V) |
| Floyd-Warshall | Adjacency Matrix (DP) | O(V³) |

---

## Features

- Two execution modes: Custom Single Test and Automated Scalability Benchmark
- Random weighted directed graph generation with configurable vertex count and edge density
- Precise execution time measurement using `time.perf_counter()`
- Logarithmic-scale execution time charts for cross-algorithm comparison
- Scalability benchmark across sizes from 10 to 1200 vertices
- Floyd-Warshall automatically skipped for V > 500 to prevent runtime degradation
- Analysis and discussion tab covering algorithmic trade-offs

---

## Tech Stack

| Component | Technology |
|---|---|
| Application Framework | Streamlit |
| Visualization | Plotly |
| Data Handling | Pandas |
| Priority Queue | Python heapq |
| Language | Python 3.x |

---

## Project Structure

```
graph-algorithm-visualizer/
|-- main.py        # Full application (backend algorithms + Streamlit UI)
|-- README.md
```

---

## Installation and Setup

**Prerequisites**: Python 3.8 or higher

1. Clone the repository:
   ```bash
   git clone https://github.com/krish-starcollab/graph-algorithm-visualizer.git
   cd graph-algorithm-visualizer
   ```

2. Install required packages:
   ```bash
   pip install streamlit plotly pandas
   ```

3. Run the application:
   ```bash
   streamlit run main.py
   ```

4. Open the browser at `http://localhost:8501`

---

## Usage

### Custom Single Test
- Set the number of vertices (V) and graph density using the sidebar sliders.
- Click "Run Evaluation" to measure and compare algorithm execution times on a single generated graph.

### Automated Scalability Benchmark
- Configure the edge density.
- Click "Run Full Benchmark" to automatically test all three algorithms across sizes: 10, 50, 100, 250, 500, 1000, and 1200 vertices.
- Results are plotted on a logarithmic scale to allow simultaneous visualization of microsecond (Dijkstra) and second-level (Floyd-Warshall) runtimes.

---

## Key Findings

- **Dijkstra with Min-Heap consistently outperforms Dijkstra with Array**, particularly as V grows beyond 250 vertices.
- **Floyd-Warshall scales poorly** due to its O(V³) complexity; it becomes impractical beyond 500 vertices.
- **Graph density does not significantly favour Array-based Dijkstra** even in dense graphs; the Min-Heap implementation retains its advantage due to the logarithmic heap operations.
- Adjacency List representation is preferred for Dijkstra; Adjacency Matrix is required for Floyd-Warshall due to its reliance on O(1) random access to edge weights.

---

## Course Context

- **Subject**: Design and Analysis of Algorithms
- **Institution**: SSN College of Engineering, Chennai
- **Program**: B.E. Computer Science Engineering, Third Year
