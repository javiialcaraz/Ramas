def find_duplicates(numbers):
    seen = set()
    duplicates = set()
    for n in numbers:
        if n in seen:
            duplicates.add(n)
        else:
            seen.add(n)
    return list(duplicates)
