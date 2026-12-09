USI Pathfinder – Design Documentation

1. Graph Overview

For this project, I used a weighted, undirected graph to represent the USI campus. The graph contains 10 waypoints (vertices) and 16 connections (edges).

Each waypoint represents a building or location on campus. The connections between them represent walkable paths, and each connection has a weight that represents the travel time in minutes.

Since the graph is undirected, connections can be traveled in both directions.

Campus Graph Diagram

graph TD
    BEC["BEC (0,0)"]
    SCI["SCI (2,1)"]
    LIB["LIB (4,2)"]
    UC["UC (2,3)"]
    RH1["RH1 (0,4)"]
    RH2["RH2 (1,5)"]
    REC["REC (4,5)"]
    PAC["PAC (5,3)"]
    PARK["PARK (6,1)"]
    HP["HP (3,0)"]

    BEC ---|4| SCI
    BEC ---|5| HP
    SCI ---|3| LIB
    SCI ---|3| UC
    SCI ---|3| HP
    UC ---|2| LIB
    UC ---|4| RH1
    UC ---|3| RH2
    RH1 ---|2| RH2
    RH2 ---|3| REC
    UC ---|5| REC
    LIB ---|3| PAC
    REC ---|4| PAC
    PAC ---|3| PARK
    LIB ---|5| PARK
    HP ---|6| PARK

The numbers on the edges represent the travel time between two locations in minutes. The coordinates come from the supplied CampusMap.py file and are used to describe where each waypoint is positioned on the map. They are not actual campus coordinates.

2. Graph Implementation

I used an adjacency list to store the graph in the Graph class inside pathfinder.py.

The adjacency list is a dictionary called adjacency. Each key represents a waypoint, and its value contains a list of the neighboring waypoints and their travel times.

For example, SCI has the following connections:

"SCI": [
    ("BEC", 4),
    ("LIB", 3),
    ("UC", 3),
    ("HP", 3)
]

Each connection is added in both directions because the graph is undirected. For example, SCI to UC and UC to SCI both have a weight of 3.

I used an adjacency list because it only stores connections that actually exist instead of storing every possible connection between locations.

Closed Connections

I used a separate set called closed_edges to keep track of connections that are temporarily closed.

Instead of removing a connection from the adjacency list, I store it in closed_edges using frozenset. This makes it so that the connection is treated the same regardless of which direction it is accessed from.

The neighbors() method checks this set and only returns connections that are currently open.

When a connection is reopened, it is removed from closed_edges. This allows the original connection to be used again without having to rebuild the graph.

Coordinates

The WAYPOINTS dictionary in CampusMap.py stores the coordinates for all 10 locations as (x, y) pairs.

These coordinates represent the positions of the locations on the illustrative campus map. They do not affect the travel times or the shortest-path calculations. The travel times come from the weights assigned to the edges in EDGES.

3. Routing Algorithm

I used Dijkstra's algorithm to find the shortest route between two locations based on travel time.

The implementation uses Python's heapq module to create a min-priority queue. This allows the algorithm to process the location with the lowest known travel time first.

The algorithm works by:

Starting with a distance of 0 for the starting location.

Adding the starting location to the priority queue.

Removing the location with the lowest travel time from the queue.

Checking its neighboring locations using neighbors().

Calculating whether traveling through a neighbor creates a shorter route.

Updating the distance and parent dictionaries when a shorter route is found.

Skipping outdated entries in the priority queue.

Reconstructing the shortest path once the destination is reached.

The function returns the total travel time and an ordered list of locations that make up the route. If there is no available route, it returns None.

If the starting location and destination are the same, it returns a travel time of 0 and a path containing only that location.

Routing Diagram

flowchart TD
    A["Route Request"] --> B["campus_route()"]
    B --> C["dijkstra()"]
    C --> D["Initialize distances, parents, and heap"]
    D --> E["Get location with lowest distance"]
    E --> F["Check for outdated entry"]
    F --> G["Get open neighbors"]
    G --> H["Check for shorter routes"]
    H --> I{"Destination reached or queue empty?"}
    I -->|No| E
    I -->|Yes| J{"Is destination reachable?"}
    J -->|Yes| K["Reconstruct path"]
    J -->|No| L["Return None"]
    K --> M["Return travel time and path"]

Handling Closed Connections

One important part of this project is making sure that the routing algorithm accounts for closed connections.

Whenever campus_route() is called, it uses the current state of the graph. Dijkstra's algorithm gets its neighbors through neighbors(), so any closed connections are automatically excluded.

Each route request starts with new distance and parent dictionaries and a new priority queue. This prevents information from previous searches from affecting new route requests.

For example, the normal travel time from SCI to UC is 3 minutes. If that connection is closed, the algorithm finds another route through LIB:

SCI → LIB = 3 minutes

LIB → UC = 2 minutes

Total = 5 minutes

After SCI–UC is reopened, the original 3-minute route becomes available again.

4. Schedule Simulation

The RunCampus.py file handles the schedule simulation.

Each schedule contains a list of locations that need to be visited in a specific order. The program finds the shortest route between each stop.

For example:

["RH1", "BEC", "LIB", "RH1"]

This schedule starts at Residence Hall 1, travels to the Business & Engineering Center, then to the Library, and finally returns to Residence Hall 1.

The simulator tests 10 schedules with at least three stops each.

Simulation Process

The simulation follows these steps:

Runs the supplied unit tests.

Routes schedules 1–5 with all connections open.

Closes the SCI–UC connection.

Checks the first five schedules again to make sure they can still route successfully without using the closed connection.

Routes schedules 6–10 while SCI–UC is still closed.

Checks that at least one schedule had to change its route because of the closure.

Reopens SCI–UC.

Checks that all 10 schedules can route successfully again.

Generates the Final Token after all checks pass.

This allows the program to demonstrate that it can handle changes to the graph without losing the original connections.

5. Project Components

The project is separated into different files and functions so that each part has its own responsibility.

Component

Purpose

CampusMap.py

Contains the supplied campus locations, coordinates, and connections.

Graph class

Stores the adjacency list and keeps track of closed connections.

dijkstra()

Finds the shortest route between two locations.

campus_route()

Connects the graph to the routing algorithm and handles route requests.

RunCampus.py

Runs the schedules and tests closures and reopening.

TestPathfinder.py

Contains the supplied tests for checking the implementation.

6. Summary

Overall, this project uses an adjacency list to store the campus graph, a set to keep track of closed connections, and a min-priority queue for Dijkstra's algorithm.

Keeping closed connections separate makes it possible to close and reopen paths without changing the original graph. Dijkstra's algorithm is then able to use the available connections to find the shortest route.

The schedule simulation tests these features by checking routes before, during, and after a connection is closed.