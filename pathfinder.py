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
        if node not in self.adjacency:
            self.adjacency[node] = []

    def add_edge(self, a, b, weight):
        # Add an undirected edge in both directions.
        if weight < 0:
            raise ValueError("Edge weights must be nonnegative.")

        # This ensures both nodes exit. 
        self.add_node(a)
        self.add_node (b)

        # This adds the undirected connection in both directions
        self.adjacency[a].append((b, weight))
        self.adjacency[b].append((a,weight))


    def close_edge(self, a, b):
        # Mark the edge between a and b as closed (does not remove it from adjacency).
        self.closed_edges.add(frozenset((a, b)))

    def reopen_edge(self, a, b):
        # Reopen the connection between a and b.
        self.closed_edges.discard(frozenset((a, b)))

    def neighbors(self, node):
        # Return (neighbor, weight) pairs for edges that are currently open.
        if node not in self.adjacency:
            return []
        
        return [
            (neighbor, weight)
            for neighbor, weight in self.adjacency[node]
            if frozenset((node, neighbor)) not in self.closed_edges
        ]


def dijkstra(graph, start, end):
    # Dijkstra's algorithm using a min-priority queue (heapq). Return
    # (total_travel_time, ordered_path) or None if `end` is unreachable
    # from `start`. Must skip stale priority-queue entries - a popped
    # distance that no longer matches the current best-known distance
    # for that node.

    # This handles an unknown starting or ending node
    if start not in graph.adjacency or end not in graph.adjacency:
        return None
    
    # This handles starting at the destination
    if start == end:
        return (0,[start])
    
    # This stores the best know distances and parent nodes.
    distances = {start: 0}
    parents = {}

    # This is min-priority queue: (distance, node)
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        # This skips outdated entries in the priority queue
        if current_distance != distances.get(current_node):
            continue
        
        # This stops once the destination has been reached optimally
        if current_node == end:
            break
        
        # This examines all currently open neighboring connections.
        for neighbor, weight in graph.neighbors(current_node):
            new_distance = current_distance + weight

            # Only update when a shorter route is found.
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                parents[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )
    # This is the case for if no route exists
    if end not in distances:
        return None

    # This reconstructs the shortest path
    path = []
    current_node = end
    
    while current_node != start:
        path.append(current_node)
        current_node = parents[current_node]
    
    path.append(start)
    path.reverse()

    return (distances[end], path)


def campus_route(map_graph, src, dest):
    # Primary entry point tying the graph and Dijkstra together. Given
    # the current state of `map_graph` (including any active closures),
    # return the shortest route from `src` to `dest`.
    return dijkstra(map_graph, src, dest)
