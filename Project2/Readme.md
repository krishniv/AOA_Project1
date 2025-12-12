# Project 2

## Files

- **Networkflow.ipynb**: Main notebook containing the Network flow bipartite matching algorithm implementation.

- **NPComplete.py**: main script that generates random bus networks (graphs), runs three algorithms (greedy, 2-approximation, pricing), verifies solution correctness, and produces runtime / quality plots.

### How to run

1. Open a terminal and go to the project folder:

```bash
cd ...AOA-Projects/Project2
```

2. Create and activate a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```

Run

```bash
python NPComplete.py 
OR
python3 NPComplete.py 
```

Outputs
- `example_graph_visualization.png` — sample graph plotted with an example cover highlighted
- `bus_stop_vertex_cover_analysis.png` — comprehensive multi-plot analysis
- `runtime_comparison.png`, `solution_quality.png` — per-metric visualizations



- **Prompts.txt**: Contains the prompts used to produce LaTeX and other content.

##Latex Template Used
https://www.overleaf.com/latex/templates/ieee-conference-template/grfzhhncsfqn
