English | [Français](README.fr.md)

# Network flow algorithms

Operations research group project at EFREI Paris (with Ruben, Aymane, Robin and Nail). We coded the classic flow algorithms in Python and tested them on 10 graphs.

## Algorithms

- **Ford-Fulkerson** for the maximum flow
- **Push-relabel** for the maximum flow, to compare with Ford-Fulkerson
- **Minimum-cost flow**, using the costs on each edge

For each graph the program shows the capacity matrix, the residual graph at each step and the final flow (flow / capacity on every edge), with the execution time.

`Complexite.py` runs the algorithms on random graphs of growing size and plots the execution times, to compare their complexity in practice.

## Run it

```bash
pip install -r requirements.txt
python Main.py
```

Pick an algorithm in the menu, then a graph number (1 to 10). The graphs are text files in `graphs/`: the first line is the number of vertices, then the capacity matrix.

Built with Python, NumPy and Matplotlib.
