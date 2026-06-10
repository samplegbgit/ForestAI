def forest_report(data):

    total_trees = 0
    species_data = {}

    for species, count in data:

        count = int(count)

        total_trees += count
        species_data[species] = count

    print("\n--- Forest Report ---\n")

    print("Total Trees:", total_trees)

    print("\nSpecies Distribution:")

    for species, count in species_data.items():
        print(f"{species}: {count}")

    dominant_species = max(
        species_data,
        key=species_data.get
    )

    print("\nMost Common Species:", dominant_species)

    if total_trees > 100:
        print("Forest Density: High ")
    else:
        print("Forest Density: Moderate")