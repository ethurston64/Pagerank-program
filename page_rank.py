import sys
import os
import time
import argparse
from random import random

from progress import Progress


def load_graph(args):
 graph = {}
    for line in args.datafile:
        node, target = line.strip().split()
        if node not in graph:
            graph[node] = []
        graph[node].append(target)
    return graph
#loads the graph from the text file and returns a dictionary (adjacency list)

def print_stats(graph):
        num_nodes = len(graph)
        num_edges = sum(len(targets) for targets in graph.values())
        print(f"Graph has {num_nodes} nodes and {num_edges} edges"
#Prints number of nodes and edges in the graph

def stochastic_page_rank(graph, args):
    hit_count = {node: 0 for node in graph}
    nodes = list(graph.keys())
    current_node = random.choice(nodes)
    hit_count[current_node] += 1

    progress = Progress(args.repeats, title="Stochastic PageRank")
    for a in range(args.repeats):
        if not graph[current_node]:
            current_node = random.choice(nodes)
        else:
            current_node = random.choice(graph[current_node])
        hit_count[current_node] += 1
        progress += 1
        progress.show()

progress.finish()
total_hits = sum(hit_count.values())
return {node: count / total_hits for node, count in hit_count.items()}
#simulates random walks on the graph and counts visits to each node

    """Stochastic PageRank estimation

    Parameters:
    graph -- a graph object as returned by load_graph()
    args -- arguments named tuple

    Returns:
    A dict that assigns each page its hit frequency

    This function estimates the Page Rank by counting how frequently
    a random walk that starts on a random node will after n_steps end
    on each node of the given graph.
    """
    raise RuntimeError("This function is not implemented yet.")


def distribution_page_rank(graph, args):
    """Probabilistic PageRank estimation

    Parameters:
    graph -- a graph object as returned by load_graph()
    args -- arguments named tuple

    Returns:
    A dict that assigns each page its probability to be reached

    This function estimates the Page Rank by iteratively calculating
    the probability that a random walker is currently on any node.
    """
    raise RuntimeError("This function is not implemented yet.")


parser = argparse.ArgumentParser(description="Estimates page ranks from link information")
parser.add_argument('datafile', nargs='?', type=argparse.FileType('r'), default=sys.stdin,
                    help="Textfile of links among web pages as URL tuples")
parser.add_argument('-m', '--method', choices=('stochastic', 'distribution'), default='stochastic',
                    help="selected page rank algorithm")
parser.add_argument('-r', '--repeats', type=int, default=1_000_000, help="number of repetitions")
parser.add_argument('-s', '--steps', type=int, default=100, help="number of steps a walker takes")
parser.add_argument('-n', '--number', type=int, default=20, help="number of results shown")


if __name__ == '__main__':
    args = parser.parse_args()
    algorithm = distribution_page_rank if args.method == 'distribution' else stochastic_page_rank

    graph = load_graph(args)

    print_stats(graph)

    start = time.time()
    ranking = algorithm(graph, args)
    stop = time.time()
    time = stop - start

    top = sorted(ranking.items(), key=lambda item: item[1], reverse=True)
    sys.stderr.write(f"Top {args.number} pages:\n")
    print('\n'.join(f'{100*v:.2f}\t{k}' for k,v in top[:args.number]))
    sys.stderr.write(f"Calculation took {time:.2f} seconds.\n")
