def quick_sort(data):
    quick_data = data.copy()
    n = len(data)
    stats = {"comparison_numbers": 0, "changed_numbers": 0}

    quick_sort_parts(0, n - 1, quick_data, stats)

    return {"sorted_data": quick_data,
            "comparison_numbers": stats["comparison_numbers"],
            "changed_numbers": stats["changed_numbers"]
            }

def quick_sort_parts(L, H, quick_data, stats):
    if L < H:
        i = L + 1
        j = H
        pivot = quick_data[L]

        while (i <= j):
            while (i <= H):
                stats["comparison_numbers"] += 1
                if (quick_data[i] <= pivot): i +=1
                else: break
            while j > L:
                stats["comparison_numbers"] += 1
                if (quick_data[j] > pivot): j -=1
                else: break

            if (i < j):
                quick_data[i], quick_data[j] = quick_data[j], quick_data[i]
                stats["changed_numbers"] += 1

        if L != j:
            quick_data[L], quick_data[j] = quick_data[j], quick_data[L]
            stats["changed_numbers"] += 1

        quick_sort_parts(L, j - 1, quick_data, stats)
        quick_sort_parts(j + 1, H, quick_data, stats)

    return quick_data

if __name__ == "__main__":
    test_sample = [75, 70, 65, 98, 78, 100, 93, 55, 61, 81, 84]
    result = quick_sort(test_sample)
    print(result)