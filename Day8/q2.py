import random
import math
# Genetic Algorithm Parameters
POPULATION_SIZE = 30
GENERATIONS = 50
TOURNAMENT_SIZE = 3
CROSSOVER_RATE = 0.80
MUTATION_RATE = 0.02
CHROMOSOME_LENGTH = 16  # Binary encoding length
X_MIN = 0
X_MAX = 10
# Objective function: f(x) = sin(x) + x
def fitness_function(x):
    return math.sin(x) + x
# Convert binary string to decimal value in range [0, 10]
def binary_to_decimal(binary):
    decimal = int(binary, 2)
    # Scale to [X_MIN, X_MAX]
    x = X_MIN + (decimal / (2**CHROMOSOME_LENGTH - 1)) * (X_MAX - X_MIN)
    return x
# Convert decimal to binary string
def decimal_to_binary(x):
    # Scale from [X_MIN, X_MAX] to [0, 2^CHROMOSOME_LENGTH - 1]
    decimal = int((x - X_MIN) / (X_MAX - X_MIN) * (2**CHROMOSOME_LENGTH - 1))
    binary = format(decimal, f'0{CHROMOSOME_LENGTH}b')
    return binary
# Initialize population with random binary strings
def initialize_population():
    population = []
    for _ in range(POPULATION_SIZE):
        chromosome = ''.join(random.choice('01') for _ in range(CHROMOSOME_LENGTH))
        population.append(chromosome)
    return population
# Evaluate fitness for entire population
def evaluate_population(population):
    fitness_values = []
    for chromosome in population:
        x = binary_to_decimal(chromosome)
        fitness = fitness_function(x)
        fitness_values.append(fitness)
    return fitness_values
def tournament_selection(population, fitness_values):
    # Randomly select k individuals
    tournament_indices = random.sample(range(len(population)), TOURNAMENT_SIZE)
    # Find the best individual in the tournament
    best_index = max(tournament_indices, key=lambda i: fitness_values[i])
    return population[best_index]
# One-point crossover
def crossover(parent1, parent2):
    if random.random() < CROSSOVER_RATE:
        # Random crossover point
        point = random.randint(1, CHROMOSOME_LENGTH - 1)
        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]
        return child1, child2
    else:
        return parent1, parent2
# Bit-flip mutation
def mutate(chromosome):
    chromosome_list = list(chromosome)
    for i in range(len(chromosome_list)):
        if random.random() < MUTATION_RATE:
            # Flip the bit
            chromosome_list[i] = '1' if chromosome_list[i] == '0' else '0'
    return ''.join(chromosome_list)
# Genetic Algorithm
def genetic_algorithm():
    print("Q2) Genetic Algorithm to maximize f(x) = sin(x) + x")
    print(f"Subject to x ∈ [0, 10]")
    print("Parameters:")
    print(f"  Population size: N={POPULATION_SIZE}")
    print(f"  Number of generations: G={GENERATIONS}")
    print(f"  Selection method: Tournament selection (k={TOURNAMENT_SIZE})")
    print(f"  Crossover operator: One-point crossover")
    print(f"  Crossover rate: Pc={CROSSOVER_RATE}")
    print(f"  Mutation operator: Bit-flip mutation")
    print(f"  Mutation rate: Pm={MUTATION_RATE} (per bit)")
    print(f"  Chromosome length: {CHROMOSOME_LENGTH} bits")   
    # Initialize population
    population = initialize_population()   
    best_overall_x = None
    best_overall_fitness = float('-inf')    
    # Evolution process
    for generation in range(GENERATIONS):
        # Evaluate fitness
        fitness_values = evaluate_population(population)       
        # Track best individual in current generation
        max_fitness_idx = fitness_values.index(max(fitness_values))
        best_chromosome = population[max_fitness_idx]
        best_x = binary_to_decimal(best_chromosome)
        best_fitness = fitness_values[max_fitness_idx]       
        # Update overall best
        if best_fitness > best_overall_fitness:
            best_overall_fitness = best_fitness
            best_overall_x = best_x       
        # Print progress every 10 generations
        if (generation + 1) % 10 == 0 or generation == 0:
            avg_fitness = sum(fitness_values) / len(fitness_values)
            print(f"Generation {generation + 1:2d}: Best x = {best_x:.6f}, "
                  f"Best f(x) = {best_fitness:.6f}, Avg f(x) = {avg_fitness:.6f}")       
        # Create new population
        new_population = []       
        while len(new_population) < POPULATION_SIZE:
            # Selection
            parent1 = tournament_selection(population, fitness_values)
            parent2 = tournament_selection(population, fitness_values)           
            # Crossover
            child1, child2 = crossover(parent1, parent2)           
            # Mutation
            child1 = mutate(child1)
            child2 = mutate(child2)            
            new_population.append(child1)
            if len(new_population) < POPULATION_SIZE:
                new_population.append(child2)       
        population = new_population
    print("FINAL RESULT:")
    print(f"  Best x value: {best_overall_x:.6f}")
    print(f"  Maximum f(x) = sin(x) + x: {best_overall_fitness:.6f}")
    print(f"  Verification: sin({best_overall_x:.6f}) + {best_overall_x:.6f} = {math.sin(best_overall_x) + best_overall_x:.6f}")
    print(f"Note: The theoretical maximum is near x ≈ 10 where f(10) ≈ {math.sin(10) + 10:.6f}")
if __name__ == "__main__":
    random.seed(42)  # For reproducibility
    genetic_algorithm()
