import heapq
import random

# PART 1: SINGLE-FLOOR PARKING BUILDING & GATE SENSORS

class SingleFloorParking:
    def __init__(self, max_capacity):
        self.max_capacity = max_capacity
        self.active_cars = {}  # Stores {plate_number: assigned_spot}

        # 2D Map of the Parking Floor: 0 = Drivable Road, 1 = Wall / Pillar
        # Entry Gate is at (0, 0)
        self.grid = [
            [0, 0, 0, 0, 0],  # Row 0: Entry Gate at (0, 0)
            [0, 1, 1, 0, 0],  # Row 1: Walls/Pillars in the middle
            [0, 0, 0, 0, 0],  # Row 2: Bottom lane
        ]

        # List of all 6 parking spots on this floor: (row, col)
        self.all_spots = [
            (0, 2), (0, 3), (0, 4),  # Top row spots
            (2, 0), (2, 2), (2, 4),  # Bottom row spots
        ]
        # Spot Sensors: True = Empty (Green light), False = Occupied (Red light)
        self.spot_sensors = {spot: True for spot in self.all_spots}

    def check_entry_gate(self, plate_number):
        """ANPR Camera + Capacity Counter at the Entry Gate."""
        if len(self.active_cars) >= self.max_capacity:
            print(f"[GATE DENIED] Parking is FULL! Car '{plate_number}' cannot enter.")
            return False
        print(f"[GATE OPEN] Welcome '{plate_number}'! ({len(self.active_cars) + 1}/{self.max_capacity} capacity)")
        return True

    def exit_gate(self, plate_number):
        """ANPR Camera at Exit Gate: frees the spot and decreases car count."""
        if plate_number in self.active_cars:
            freed_spot = self.active_cars.pop(plate_number)
            self.spot_sensors[freed_spot] = True  # Sensor sees spot is now empty
            print(f"[EXIT GATE] Car '{plate_number}' left. Spot {freed_spot} is now EMPTY.")

    def get_empty_spots(self):
        """Returns a list of all spots where the sensor says 'Empty'."""
        return [spot for spot, is_empty in self.spot_sensors.items() if is_empty]


# PART 2: A* PATHFINDING 

def get_neighbors(grid, current):
    """Finds valid next steps (Up, Down, Left, Right)."""
    r, c = current
    rows, cols = len(grid), len(grid[0])
    neighbors = []

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
            neighbors.append((nr, nc))

    return neighbors

def astar_shortest_distance(grid, start, goal):
    """Calculates the shortest step distance from 'start' to 'goal'."""
    open_list = [(0, start)]
    cost_so_far = {start: 0}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            return cost_so_far[current]

        for next_pos in get_neighbors(grid, current):
            new_cost = cost_so_far[current] + 1
            if new_cost < cost_so_far.get(next_pos, float('inf')):
                cost_so_far[next_pos] = new_cost
                # Manhattan straight-line distance estimate
                heuristic = abs(next_pos[0] - goal[0]) + abs(next_pos[1] - goal[1])
                heapq.heappush(open_list, (new_cost + heuristic, next_pos))

    return float('inf')


# PART 3: GENETIC ALGORITHM

def assign_spots_with_ga(distances, num_cars, num_spots):
    """Assigns each car a strictly unique spot index with minimum total distance."""
    # Create 20 random valid plans with NO duplicate spot numbers
    population = [random.sample(range(num_spots), num_cars) for _ in range(20)]

    def total_distance(plan):
        return sum(distances[spot] for spot in plan)

    for _ in range(30):
        population.sort(key=total_distance)
        next_gen = population[:4]  # Keep top 4 best plans

        while len(next_gen) < 20:
            plan = random.choice(population[:10])[:]
            # Mutation: replace one car's spot with an unused empty spot
            unused = list(set(range(num_spots)) - set(plan))
            if unused:
                car_idx = random.randrange(num_cars)
                plan[car_idx] = random.choice(unused)
            next_gen.append(plan)

        population = next_gen

    return min(population, key=total_distance)


# PART 4: RUN THE SINGLE-FLOOR SMART PARKING SYSTEM
if __name__ == "__main__":
    parking = SingleFloorParking(max_capacity=4)
    entry_gate = (0, 0)

    arriving_plates = ["ABC-111", "XYZ-222", "LMN-333", "QWE-444", "FULL-555"]
    allowed_cars = []

    print("--- STEP 1: ENTRY GATE CHECKS ---")
    for plate in arriving_plates:
        if parking.check_entry_gate(plate):
            allowed_cars.append(plate)

    empty_spots = parking.get_empty_spots()

    print("\n--- STEP 2: A* CALCULATES DISTANCES FROM GATE ---")
    distances = [astar_shortest_distance(parking.grid, entry_gate, spot) for spot in empty_spots]

    print("\n--- STEP 3: GENETIC ALGORITHM ASSIGNS UNIQUE SPOTS ---")
    best_plan = assign_spots_with_ga(distances, len(allowed_cars), len(empty_spots))

    for car_idx, spot_idx in enumerate(best_plan):
        plate = allowed_cars[car_idx]
        chosen_spot = empty_spots[spot_idx]
        dist = distances[spot_idx]

        parking.active_cars[plate] = chosen_spot
        parking.spot_sensors[chosen_spot] = False

        print(f"Car '{plate}' ---> Assigned Spot {chosen_spot} | Distance: {dist} steps")

    print("\n--- STEP 4: CAR EXITS & FREES SPACE ---")
    parking.exit_gate("ABC-111")
    parking.check_entry_gate("FULL-555")
