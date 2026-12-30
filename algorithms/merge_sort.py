def merge_sort(data):
    merge_data = data.copy()
    n = len(data)
    stats = {"comparison_numbers": 0, "changed_numbers": 0}

    merge_sort_parts(0, n - 1, merge_data, stats)

    return {"sorted_data": merge_data,
            "comparison_numbers": stats["comparison_numbers"],
            "changed_numbers": stats["changed_numbers"]
            }

def merge_sort_parts(L, H, merge_data, stats):
    if L < H:
        mid_index = (L + H) // 2
        merge_sort_parts(L, mid_index, merge_data, stats)
        merge_sort_parts(mid_index + 1, H, merge_data, stats)
        merge(L, mid_index, H, merge_data, stats)

def merge(L, mid_index, H, merge_data, stats):
    left = merge_data[L:mid_index+1]
    right = merge_data[mid_index+1:H+1]

    i = 0
    j = 0
    k = L

    while i < len(left) and j < len(right):
        stats["comparison_numbers"] += 1
        if left[i] <= right[j]:
            merge_data[k] = left[i]
            i += 1
        else:
            merge_data[k] = right[j]
            j += 1
        stats["changed_numbers"] += 1
        k += 1

    while i < len(left):
        merge_data[k] = left[i]
        i += 1
        k += 1
        stats["changed_numbers"] += 1

    while j < len(right):
        merge_data[k] = right[j]
        j += 1
        k += 1
        stats["changed_numbers"] += 1

if __name__ == "__main__":
    test_sample = [12, 17, 15, 8, 25, 37, 10, 20]
    result = merge_sort(test_sample)
    print(result)