import sys
import time
import argparse
import random
from progress import Progress
import timeit
from collections import defaultdict


def load_graph(args):
    graph = defaultdict(list)
    for line in args.datafile:
        node, target = line.strip().split()
        graph[node].append(target)
    return dict(graph)
#loads the graph from the text file and returns a dictionary (adjacency list)

def print_stats(graph):
        num_nodes = len(graph)
        num_edges = sum(len(targets) for targets in graph.values())
        print(f"Graph has {num_nodes} nodes and {num_edges} edges")
#Prints number of nodes and edges in the graph

def stochastic_page_rank(graph, args):
    hit_count = {node: 0 for node in graph}
    nodes = list(graph.keys())
    current_node = random.choice(nodes)
    hit_count[current_node] += 1

    progress = Progress(args.repeats, title="Stochastic PageRank")
    for loop in range(args.repeats):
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

def distribution_page_rank(graph, args):
    nodes = list(graph.keys())
    n = len(nodes)
    node_prob = {node: 1 / n for node in nodes}

    progress = Progress(args.steps, title="Distribution PageRank")
    for loop in range(args.steps):
        next_prob = {node: 0 for node in nodes}
        for source, targets in graph.items():
            if not targets:
                continue
            prob_share = node_prob[source] / len(targets)
            for dest in targets:
                next_prob[dest] += prob_share
        node_prob = next_prob
        progress += 1
        progress.show()

    progress.finish()
    return node_prob
#This function estimates the Page Rank by iteratively calculating the probability that a random walker is currently on any node

def measure_time(graph, args, algorithm):
    start_time = timeit.default_timer()
    algorithm(graph, args)
    end_time = timeit.default_timer()
    return end_time - start_time
#Measures the execution time of a given algorithm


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

    elapsed_time = measure_time(graph, args, algorithm)
    print(f"\nExecution time: {elapsed_time:.4f} seconds")

    start = time.time()
    ranking = algorithm(graph, args)
    stop = time.time()
    time = stop - start

    top = sorted(ranking.items(), key=lambda item: item[1], reverse=True)
    sys.stderr.write(f"Top {args.number} pages:\n")
    print('\n'.join(f'{100*v:.2f}\t{k}' for k,v in top[:args.number]))
    sys.stderr.write(f"Calculation took {time:.2f} seconds.\n")
