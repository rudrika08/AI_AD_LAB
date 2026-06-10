import heapq
def manhattan(a, b):
	return abs(a[0] - b[0]) + abs(a[1] - b[1])
def best_first_search(grid, start, goal):
	rows = len(grid)
	cols = len(grid[0]) if rows else 0
	frontier = []
	heapq.heappush(frontier, (manhattan(start, goal), start, [start]))
	visited = set()
	while frontier:
		_, current, path = heapq.heappop(frontier)
		if current == goal:
			return path
		if current in visited:
			continue
		visited.add(current)
		r, c = current
		for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
			nr, nc = r + dr, c + dc
			if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != 1:
				nxt = (nr, nc)
				if nxt not in visited:
					h = manhattan(nxt, goal)
					heapq.heappush(frontier, (h, nxt, path + [nxt]))
	return None
def print_grid(grid, path, start, goal):
	path_set = set(path or [])
	for r in range(len(grid)):
		row = []
		for c in range(len(grid[0])):
			cell = (r, c)
			if cell == start:
				row.append("S")
			elif cell == goal:
				row.append("G")
			elif grid[r][c] == 1:
				row.append("#")
			elif cell in path_set:
				row.append("*")
			else:
				row.append(".")
		print(" ".join(row))
if __name__ == "__main__":
	grid = [
		[0, 0, 0, 0, 0],
		[0, 1, 1, 0, 0],
		[0, 0, 0, 1, 0],
		[0, 1, 0, 0, 0],
		[0, 0, 0, 1, 0],
	]
	start = (0, 0)
	goal = (4, 4)
	path = best_first_search(grid, start, goal)
	if path:
		print("Path found:", path)
		print_grid(grid, path, start, goal)
	else:
		print("No path found.")
