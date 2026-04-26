import random


POPULATION_SIZE = 100
GENERATIONS = 500
CROSSOVER_RATE = 0.7
MUTATION_RATE = 0.1
TOURNAMENT_SIZE = 4
ELITE_COUNT = 2

random.seed(1)


def chromosome_stats(chromosome, items):
    total_weight = 0
    total_benefit = 0
    selected_count = 0

    for i in range(len(chromosome)):
        if chromosome[i] == 1:
            weight, benefit = items[i]
            total_weight += weight
            total_benefit += benefit
            selected_count += 1

    return total_weight, total_benefit, selected_count


def repair_chromosome(chromosome, items, capacity):
    while True:
        total_weight, _, _ = chromosome_stats(chromosome, items)

        if total_weight <= capacity:
            break

        selected_items = []

        for i in range(len(chromosome)):
            if chromosome[i] == 1:
                weight, benefit = items[i]
                ratio = benefit / weight
                selected_items.append((ratio, i))

        if len(selected_items) == 0:
            break

        selected_items.sort()

        worst_item_index = selected_items[0][1]
        chromosome[worst_item_index] = 0

    return chromosome


def solution_score(chromosome, items, capacity):
    total_weight, total_benefit, selected_count = chromosome_stats(chromosome, items)

    if total_weight > capacity:
        return 0, 0, -10**9

    return total_benefit, selected_count, -total_weight


def create_random_chromosome(items, capacity):
    chromosome = []

    for _ in range(len(items)):
        chromosome.append(random.randint(0, 1))

    chromosome = repair_chromosome(chromosome, items, capacity)

    return chromosome


def create_initial_population(items, capacity):
    population = []

    for _ in range(POPULATION_SIZE):
        chromosome = create_random_chromosome(items, capacity)
        population.append(chromosome)

    return population


def tournament_selection(population, items, capacity):
    candidates = random.sample(population, TOURNAMENT_SIZE)

    best = candidates[0]

    for candidate in candidates:
        if solution_score(candidate, items, capacity) > solution_score(best, items, capacity):
            best = candidate

    return best.copy()


def crossover(parent1, parent2):
    if len(parent1) <= 1:
        return parent1.copy(), parent2.copy()

    if random.random() > CROSSOVER_RATE:
        return parent1.copy(), parent2.copy()

    point = random.randint(1, len(parent1) - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2


def mutate(chromosome):
    for i in range(len(chromosome)):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]

    return chromosome


def solve_knapsack(items, capacity):
    population = create_initial_population(items, capacity)

    for _ in range(GENERATIONS):
        population.sort(
            key=lambda chromosome: solution_score(chromosome, items, capacity),
            reverse=True
        )

        new_population = []

        for i in range(ELITE_COUNT):
            new_population.append(population[i].copy())

        while len(new_population) < POPULATION_SIZE:
            parent1 = tournament_selection(population, items, capacity)
            parent2 = tournament_selection(population, items, capacity)

            child1, child2 = crossover(parent1, parent2)

            child1 = mutate(child1)
            child2 = mutate(child2)

            child1 = repair_chromosome(child1, items, capacity)
            child2 = repair_chromosome(child2, items, capacity)

            new_population.append(child1)

            if len(new_population) < POPULATION_SIZE:
                new_population.append(child2)

        population = new_population

    best_chromosome = max(
        population,
        key=lambda chromosome: solution_score(chromosome, items, capacity)
    )

    selected_items = []

    for i in range(len(best_chromosome)):
        if best_chromosome[i] == 1:
            selected_items.append(items[i])

    return best_chromosome, selected_items


def main():
    capacity = 15

    items = [
        (5, 4),
        (7, 6),
        (5, 3),
        (4, 5),
        (2, 4),
        (6, 7),
        (2, 4),
        (3, 2)
    ]

    best_chromosome, selected_items = solve_knapsack(items, capacity)

    total_weight = sum(weight for weight, benefit in selected_items)
    total_benefit = sum(benefit for weight, benefit in selected_items)

    print("Best chromosome:")
    print(best_chromosome)

    print()
    print("Total benefit:", total_benefit)
    print("Total weight:", total_weight)
    print("Number of selected items:", len(selected_items))

    print()
    print("Selected items:")

    for weight, benefit in selected_items:
        print("Weight:", weight, "Benefit:", benefit)


main()