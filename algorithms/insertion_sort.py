def insertion_sort(data):
    insertion_data = data.copy()
    n = len(data)
    change_num = 0
    comparison_num = 0

    for i in range(1, n):
        element = insertion_data[i]
        j = i - 1

        while j >= 0:
            comparison_num += 1
            if element < insertion_data[j]:
                change_num += 1
                insertion_data[j + 1] = insertion_data[j]
                j -= 1
            else:
                break

        insertion_data[j + 1] = element

    return {"sorted_data": insertion_data,
            "comparison_numbers": comparison_num,
            "changed_numbers": change_num
            }

if __name__ == "__main__":
    test_sample = [50, 60, 40, 20, 10]
    result = insertion_sort(test_sample)
    print(result)