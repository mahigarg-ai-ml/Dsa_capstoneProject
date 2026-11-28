import heapq
import time
import random

# Smart Delivery Route Optimization System

# Graph using Dictionary (Hashing)
graph = {
    "Depot": {"A": 4, "B": 2},
    "A": {"Depot": 4, "C": 5, "D": 10},
    "B": {"Depot": 2, "C": 3, "E": 8},
    "C": {"A": 5, "B": 3, "D": 2, "E": 6},
    "D": {"A": 10, "C": 2, "F": 3},
    "E": {"B": 8, "C": 6, "F": 2},
    "F": {"D": 3, "E": 2}
}


# Display all locations
def show_locations():
    print("\nDelivery Locations:")
    for location in graph:
        print(location)


# Display graph
def show_graph():
    print("\nDelivery Network:")
    for location in graph:
        print(location, ":", graph[location])


# Add new location
def add_location():
    name = input("Enter location name: ").strip()

    if name == "":
        print("Location name cannot be empty.")
    elif name in graph:
        print("Location already exists.")
    else:
        graph[name] = {}
        print("Location added successfully.")


# Add route
def add_route():
    start = input("Enter starting location: ").strip()
    end = input("Enter destination: ").strip()

    if start not in graph or end not in graph:
        print("Invalid location.")
        return

    if start == end:
        print("Both locations cannot be the same.")
        return

    try:
        distance = float(input("Enter distance: "))

        if distance <= 0:
            print("Distance must be positive.")
            return

        graph[start][end] = distance
        graph[end][start] = distance

        print("Route added successfully.")

    except ValueError:
        print("Please enter a valid distance.")


# Dijkstra shortest path algorithm
def dijkstra(start):

    distances = {}
    previous = {}

    for location in graph:
        distances[location] = float("inf")
        previous[location] = None

    distances[start] = 0

    # Priority Queue (Heap)
    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current = heapq.heappop(priority_queue)

        if current_distance > distances[current]:
            continue

        for neighbour, distance in graph[current].items():

            new_distance = current_distance + distance

            if new_distance < distances[neighbour]:

                distances[neighbour] = new_distance
                previous[neighbour] = current

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbour)
                )

    return distances, previous


# Create shortest route
def get_path(previous, destination):

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    return path


# Find shortest delivery route
def shortest_route():

    show_locations()

    start = input("\nEnter starting location: ").strip()
    destination = input("Enter destination: ").strip()

    if start not in graph or destination not in graph:
        print("Invalid location.")
        return

    if start == destination:
        print("You are already at the destination.")
        return

    distances, previous = dijkstra(start)

    if distances[destination] == float("inf"):
        print("No route available. Locations are disconnected.")
    else:
        path = get_path(previous, destination)

        print("\nShortest Route:")
        print(" -> ".join(path))

        print("Total Distance:", distances[destination])


# Greedy delivery scheduling
def delivery_schedule():

    current = "Depot"
    remaining = [location for location in graph
                 if location != "Depot"]

    schedule = ["Depot"]
    total_distance = 0

    while remaining:

        distances, previous = dijkstra(current)

        reachable = []

        for location in remaining:
            if distances[location] != float("inf"):
                reachable.append((distances[location], location))

        if not reachable:
            print("Some locations cannot be reached:", remaining)
            break

        distance, nearest = min(reachable)

        path = get_path(previous, nearest)

        schedule.extend(path[1:])

        total_distance += distance
        current = nearest

        remaining.remove(nearest)

    print("\nGreedy Delivery Schedule:")
    print(" -> ".join(schedule))

    print("Total Travel Distance:", total_distance)


# Visualize delivery network
def visualize_graph():

    try:
        import matplotlib.pyplot as plt

        locations = list(graph.keys())
        positions = {}

        for i, location in enumerate(locations):
            angle = 2 * 3.14159 * i / len(locations)

            import math
            positions[location] = (
                math.cos(angle),
                math.sin(angle)
            )

        plt.figure(figsize=(8, 6))

        for location in graph:

            x1, y1 = positions[location]

            for neighbour, distance in graph[location].items():

                x2, y2 = positions[neighbour]

                if location < neighbour:
                    plt.plot([x1, x2], [y1, y2])
                    plt.text(
                        (x1 + x2) / 2,
                        (y1 + y2) / 2,
                        str(distance)
                    )

        for location in locations:

            x, y = positions[location]

            plt.scatter(x, y, s=700)
            plt.text(x, y, location,
                     ha="center", va="center")

        plt.title("Smart Delivery Route Network")
        plt.axis("off")
        plt.show()

    except ImportError:
        print("Install matplotlib to visualize the graph.")


# Performance analysis
def performance_analysis():

    print("\nPerformance Analysis")

    for size in [10, 50, 100, 200]:

        test_graph = {}

        for i in range(size):
            test_graph["L" + str(i)] = {}

        for i in range(size - 1):
            a = "L" + str(i)
            b = "L" + str(i + 1)

            test_graph[a][b] = 5
            test_graph[b][a] = 5

        start_time = time.perf_counter()

        # Simple traversal benchmark
        visited = []
        queue = ["L0"]

        while queue:
            current = queue.pop(0)

            if current not in visited:
                visited.append(current)

                for neighbour in test_graph[current]:
                    if neighbour not in visited:
                        queue.append(neighbour)

        end_time = time.perf_counter()

        print(
            "Locations:", size,
            "| Time:",
            round(end_time - start_time, 6),
            "seconds"
        )


# Complexity analysis
def complexity_analysis():

    print("\nAlgorithm Complexity")

    print("Graph Storage: O(V + E)")
    print("Dijkstra Algorithm: O((V + E) log V)")
    print("Graph Space: O(V + E)")
    print("Greedy Scheduling: Repeated Dijkstra searches")

    print("\nV = Number of locations")
    print("E = Number of routes")


# Main menu
def main():

    while True:

        print("\n================================")
        print(" SMART DELIVERY ROUTE SYSTEM")
        print("================================")

        print("1. Show Delivery Locations")
        print("2. Add New Location")
        print("3. Add New Route")
        print("4. Show Delivery Network")
        print("5. Find Shortest Route")
        print("6. Generate Delivery Schedule")
        print("7. Visualize Delivery Network")
        print("8. Performance Analysis")
        print("9. Complexity Analysis")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_locations()

        elif choice == "2":
            add_location()

        elif choice == "3":
            add_route()

        elif choice == "4":
            show_graph()

        elif choice == "5":
            shortest_route()

        elif choice == "6":
            delivery_schedule()

        elif choice == "7":
            visualize_graph()

        elif choice == "8":
            performance_analysis()

        elif choice == "9":
            complexity_analysis()

        elif choice == "0":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()