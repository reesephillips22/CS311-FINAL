* Complexity Audit

** Data Structure Choices

The project uses a weighted adjacency list to represent the campus map. Each vertex stores a list of neighboring vertices and the travel time required to reach them. An adjacency list was chosen because it stores only existing connections, making it space-efficient for a graph with relatively few edges compared to the number of possible connections.

A separate set called `closed_edges` stores temporarily unavailable connections. Using a set allows edges to be closed and reopened without modifying the original adjacency list. The `frozenset` representation ensures that an undirected connection is treated the same in both directions.

Dijkstra's algorithm uses Python's `heapq` module to implement a min-priority queue. This allows the algorithm to efficiently select the unvisited vertex with the smallest known travel time.

 ** Complexity Analysis

Let V represent the number of vertices (campus locations), and E represent the number of edges (connections between locations).

-- Graph Storage — O(V + E) --

The adjacency list requires O(V + E) space because it stores every vertex and both directions of each undirected edge. The closure set requires additional space proportional to the number of closed edges.

 -- Dijkstra's Algorithm — O((V + E) log V) -- 

Using an adjacency list and a min-heap, Dijkstra's algorithm has a time complexity of O((V + E) log V). Each vertex can be added to the priority queue when a shorter path is discovered, and examining the neighbors of each vertex requires processing the graph's edges. Heap operations take logarithmic time.

The algorithm also uses O(V) additional space for the distance dictionary, parent dictionary, and priority queue.

** Conclusion

The adjacency list and min-heap provide an efficient way to represent the campus map and calculate shortest routes. Keeping closures separate allows the program to handle temporary campus connection changes without rebuilding the graph or affecting previously returned routes.