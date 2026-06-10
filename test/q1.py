import random
def objective(x: int) -> int:
	return x * x + 4 * x + 4
def decode_gene(gene: int) -> int:
	return -10 + (gene % 21)
def tournament_select(population: list[int], k: int = 3) -> int:
	contenders = random.sample(population, k)
	return min(contenders, key=lambda g: objective(decode_gene(g)))
def crossover(parent1: int, parent2: int) -> tuple[int, int]:
	point = random.randint(1, 4)
	low_mask = (1 << point) - 1
	high_mask = 0b11111 ^ low_mask
	child1 = (parent1 & high_mask) | (parent2 & low_mask)
	child2 = (parent2 & high_mask) | (parent1 & low_mask)
	return child1, child2
def mutate(gene: int, mutation_rate: float) -> int:
	for bit in range(5):
		if random.random() < mutation_rate:
			gene ^= 1 << bit
	return gene & 0b11111
def genetic_algorithm(
	pop_size: int = 20,
	generations: int = 60,
	mutation_rate: float = 0.05,
	seed: int = 42,
) -> tuple[int, int]:
	random.seed(seed)
	population = [random.randint(0, 31) for _ in range(pop_size)]
	for _ in range(generations):
		best = min(population, key=lambda g: objective(decode_gene(g)))
		new_population = [best]
		while len(new_population) < pop_size:
			p1 = tournament_select(population)
			p2 = tournament_select(population)
			c1, c2 = crossover(p1, p2)
			c1 = mutate(c1, mutation_rate)
			c2 = mutate(c2, mutation_rate)
			new_population.extend([c1, c2])
		population = new_population[:pop_size]
	best_gene = min(population, key=lambda g: objective(decode_gene(g)))
	best_x = decode_gene(best_gene)
	best_fx = objective(best_x)
	return best_x, best_fx
if __name__ == "__main__":
	x_min, f_min = genetic_algorithm()
	print(f"Best x found: {x_min}")
	print(f"Minimum value F(x): {f_min}")
