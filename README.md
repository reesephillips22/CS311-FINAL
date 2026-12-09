# USI Pathfinder

**CS 311 – Data Structures & Algorithms**  
Project 2 · Fall 2026

USI Pathfinder is a campus routing program that uses a weighted, undirected graph and Dijkstra's shortest-path algorithm to find the fastest routes between campus locations.

The program supports temporary closed connections, automatic rerouting, and schedule simulation using the supplied campus map.

## Requirements

- Python 3.11 or later
- Python standard library only
- No external packages required

## Project Structure

| File | Description |
|---|---|
| `pathfinder.py` | Graph implementation, Dijkstra's algorithm, and campus routing |
| `CampusMap.py` | Supplied campus locations, coordinates, and weighted connections |
| `RunCampus.py` | Schedule simulation and Final Token generation |
| `TestPathfinder.py` | Supplied unit tests |
| `DESIGN.md` | Graph design and system architecture |
| `Complexity Audit.md` | Time and space complexity analysis |

## Implementation

The project uses a weighted adjacency list to represent the campus map. Each connection is stored in both directions because the graph is undirected.

Temporarily closed connections are stored separately in a set called `closed_edges`. This allows connections to be closed and reopened without modifying the original graph.

Dijkstra's algorithm uses Python's `heapq` module to find the shortest route based on travel time. The routing function accounts for currently closed connections and returns the total travel time and ordered path.

## Running the Project

Open a terminal in the project directory.

Run the supplied unit tests:

```sh
python -m unittest -v TestPathfinder.py
```

Run the campus simulator:

```sh
python RunCampus.py
```

The simulator runs the supplied tests and evaluates 10 campus schedules. It checks routing before and after a connection closure, verifies rerouting, and confirms that routes work again after reopening the connection.

After all checks pass, enter your own USI username when prompted. The simulator generates a Final Token for submission.

## GitHub Setup

Choose **Use this template** on the instructor's GitHub repository to create your own repository.

Clone your repository and push your completed project to your own GitHub account.

If you cloned the instructor repository directly instead, create an empty repository under your own GitHub account and replace `<your-repository-url>` with your new repository URL.

```sh
git remote rename origin upstream
git remote add origin <your-repository-url>
git remote -v
git branch --show-current
git push -u origin main
```

Check that `origin` points to your own repository. If your branch has a different name, use that branch instead of `main`.

## Submission

Submit the following through Blackboard:

1. Your GitHub repository URL.
2. Your final commit SHA.
3. Your `v1.0-final` Git tag.
4. Your Final Token.
5. A screenshot showing the successful simulator run and Final Token.
6. The raw terminal log from the same run.

Make sure the repository includes all required source files and documentation.

Do not include virtual environments, Python cache files, credentials, or unrelated coursework.
