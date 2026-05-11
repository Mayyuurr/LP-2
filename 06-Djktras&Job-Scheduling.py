import heapq

# --- 1. SINGLE-SOURCE SHORTEST PATH (DIJKSTRA'S) ---
def dijkstra(graph, start):
    """
    Greedily visits the nearest unvisited node to find the 
    shortest path from the start node to all others.
    """
    # distances[node] = shortest distance from start
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    
    # Priority queue stores (distance, node)
    pq = [(0, start)]

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        # If we found a longer path already, skip it
        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            # Greedy Choice: If a shorter path is found, update and explore
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    return distances

# --- 2. JOB SCHEDULING PROBLEM (WITH DEADLINES) ---
def job_scheduling(jobs, t):
    """
    Greedily selects the most profitable jobs that can be completed within deadlines.
    Jobs format: (ID, Deadline, Profit)
    """
    # Greedy Choice: Sort jobs in descending order of profit
    jobs.sort(key=lambda x: x[2], reverse=True)

    result = [None] * t  # To store job IDs
    slot = [False] * t    # To keep track of free time slots
    total_profit = 0

    for i in range(len(jobs)):
        # Try to find a free slot for this job (starting from the latest possible slot)
        for j in range(min(t, jobs[i][1]) - 1, -1, -1):
            if not slot[j]:
                slot[j] = True
                result[j] = jobs[i][0]
                total_profit += jobs[i][2]
                break
    
    return result, total_profit

# --- MAIN EXECUTION ---
if __name__ == "__main__":

    # --- SSSP Demonstration ---
    print("=== Dijkstra's Single-Source Shortest Path ===")
    example_graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1}
    }
    shortest_paths = dijkstra(example_graph, 'A')
    print(f"Shortest distances from A: {shortest_paths}\n")

    # --- Job Scheduling Demonstration ---
    print("=== Job Scheduling Problem ===")
    # (Job ID, Deadline, Profit)
    job_data = [
        ('J1', 2, 100),
        ('J2', 1, 19),
        ('J3', 2, 27),
        ('J4', 1, 25),
        ('J5', 3, 15)
    ]
    max_time_slots = 3
    scheduled_jobs, profit = job_scheduling(job_data, max_time_slots)
    print(f"Scheduled Sequence: {[j for j in scheduled_jobs if j]}")
    print(f"Total Profit: {profit}")

    