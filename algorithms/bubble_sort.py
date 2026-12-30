def bubble_sort(data):
    bubble_data = data.copy()
    n = len(data)
    change_num = 0
    comparison_num = 0

    for i in range(n - 1):
        changed = False
        for j in range(n - 1 - i):
            comparison_num += 1
            if bubble_data[j] > bubble_data[j + 1]:
                bubble_data[j], bubble_data[j + 1] = bubble_data[j + 1], bubble_data[j]
                change_num += 1
                changed = True
        
        if not changed:
            break

    return {"sorted_data": bubble_data, "comparison_numbers": comparison_num, "changed_numbers": change_num}


if __name__ == "__main__":
    test_sample = [5, 2, 9, 1]
    result = bubble_sort(test_sample)
    print(result)