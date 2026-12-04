def insert_sort(counts: dict) -> list[tuple]:
    """Create a list of tuples from the given dict and sort the values based on the number of their repetition"""
    counts_list = [(key, value) for key, value in counts.items()]
    for i in range(len(counts_list) - 1):
        biggest = i
        for j in range(i + 1, len(counts_list)):
            if counts_list[j][1] > counts_list[biggest][1]:
                biggest = j
        counts_list[i], counts_list[biggest] = counts_list[biggest], counts_list[i]

    return counts_list


def count_items(items: list) -> dict:
    """Count the number of appearance of the values in the given list"""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def top_k(items: dict, k: int) -> list[tuple]:
    """Count and sort the values"""
    counts = count_items(items)
    return insert_sort(counts)[:k]


if __name__ == "__main__":
    print(
        top_k(["wind", "wind", "star", "sun", "wind", "sun", "star"], 2)
    )
