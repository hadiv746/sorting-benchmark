def selection_sort(data):
    selection_data = data.copy()
    n = len(data)
    change_num = 0
    comparison_num = 0

    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            comparison_num += 1
            if selection_data[j] < selection_data[min_index]:
                min_index = j

        if min_index != i:
            selection_data[i], selection_data[min_index] = selection_data[min_index], selection_data[i]
            change_num += 1

    return {"sorted_data": selection_data,
            "comparison_numbers": comparison_num,
            "changed_numbers": change_num
            }

if __name__ == "__main__":
    test_sample = [88, 77, 66, 55, 44, 33]
    result = selection_sort(test_sample)
    print(result)