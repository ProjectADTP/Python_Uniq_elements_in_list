unique_elements = set(input("Введите список уникальных элементов через пробел: ").split())
print(f"В списке {len(unique_elements)} уникальных элементов:", *unique_elements, sep=" ")