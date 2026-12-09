# Project 2: USI Pathfinder - starter.
#
# Complete Graph, dijkstra, and campus_route below. See
# Project 2 USI Pathfinder.pdf for the assignment requirements.

import heapq
from typing import Tuple

Node = str
Edge = Tuple[Node, Node, float]


class Graph:
    # Weighted, undirected graph as an adjacency list.

    def __init__(self):
        self.adjacency = {}
        # Keep closed pairs separate so reopening an edge restores access
        # without rebuilding the adjacency list.
        self.closed_edges = set()

    def add_node(self, node):
        # TODO
        raise NotImplementedError

    def add_edge(self, a, b, weight):
        # Add an undirected edge in both directions.
        # TODO
        raise NotImplementedError

    def close_edge(self, a, b):
        # Mark the edge between a and b as closed (does not remove it from adjacency).
        # TODO
        raise NotImplementedError

    def reopen_edge(self, a, b):
        # Reopen the connection between a and b.
        # TODO
        raise NotImplementedError

    def neighbors(self, node):
        # Return (neighbor, weight) pairs for edges that are currently open.
        # TODO
        raise NotImplementedError


def dijkstra(graph, start, end):
    # Dijkstra's algorithm using a min-priority queue (heapq). Return
    # (total_travel_time, ordered_path) or None if `end` is unreachable
    # from `start`. Must skip stale priority-queue entries - a popped
    # distance that no longer matches the current best-known distance
    # for that node.
    # TODO
    raise NotImplementedError


def campus_route(map_graph, src, dest):
    # Primary entry point tying the graph and Dijkstra together. Given
    # the current state of `map_graph` (including any active closures),
    # return the shortest route from `src` to `dest`.
    # TODO
    raise NotImplementedError
