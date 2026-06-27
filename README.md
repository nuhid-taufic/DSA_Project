# DNA Analysis System

A comprehensive web-based application designed to analyze DNA sequences and track viral mutations using core Data Structures and Algorithms (DSA). This project features a Python/Django backend and a modern, minimalist frontend with interactive graph visualizations.

## 🧬 Core Algorithms & Data Structures

This project practically implements several fundamental computer science algorithms to solve biological data problems:

1. **Needleman-Wunsch Algorithm & Stack**
   - **Purpose:** Global sequence alignment of a patient's DNA against known virus strains.
   - **Implementation:** Uses dynamic programming with a custom scoring matrix (Match: +1, Mismatch: -1, Gap: -2). The backtracking phase utilizes a **Stack** data structure to correctly trace the optimal alignment path.

2. **Knuth-Morris-Pratt (KMP) Algorithm**
   - **Purpose:** Exact pattern matching to find specific short DNA markers (e.g., 'ATCG') within a patient's long DNA sequence.
   - **Implementation:** Precomputes the Longest Prefix Suffix (LPS) array to achieve efficient linear search time without redundant string comparisons.

3. **Graph Data Structure (BFS & DFS)**
   - **Purpose:** Representing and analyzing a virus mutation tree (phylogenetic tree).
   - **Implementation:** 
     - Nodes represent specific virus strains, and directed edges represent mutation events.
     - **Breadth-First Search (BFS):** Used to find and list all related variants level-by-level based on their mutational distance from a root strain.
     - **Depth-First Search (DFS):** Used to trace a deep, continuous mutation lineage from an original strain down to a specific variant.

4. **Queue Data Structure**
   - **Purpose:** Managing and processing bulk DNA samples.
   - **Implementation:** Enqueues predefined virus DNA sequences and sequentially dequeues them (FIFO) for processing against the patient's DNA.

## 💻 Tech Stack

- **Backend:** Python 3, Django (REST API)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Visualization:** [Cytoscape.js](https://js.cytoscape.org/) for rendering the interactive hierarchical phylogenetic tree and animating algorithm traversals.

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed on your system.
- `django` and `django-cors-headers` packages.

### Running the Project Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/nuhid-taufic/DSA_Project.git
   cd DSA_Project
   ```

2. **Start the Django Backend:**
   A custom server script is included to start the lightweight Django API:
   ```bash
   python3 run_server.py runserver 8000
   ```
   *The API will be available at `http://localhost:8000`.*

3. **Launch the Frontend:**
   - Open the `frontend/index.html` file directly in any modern web browser.
   - Enter a patient DNA sequence, specify a DNA marker, and click **"Analyze Sequence"** to see the algorithmic results and interactive graph.

## 🎨 UI/UX Features
- **Minimalist Design:** A strictly professional, clean interface utilizing a solid color palette (no gradients or heavy shadows).
- **Interactive Graph:** Clickable nodes reveal DNA mutations character-by-character, highlighting exact mutation points.
- **Traversal Animations:** Step-by-step visual demonstrations of BFS (Queue logic) and DFS (Stack logic) traversals directly on the Cytoscape canvas.
