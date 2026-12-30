def radix_sort(data):
    radix_data = data.copy()
    n = len(data)
    comparison_num = 0
    change_num = 0

    if n <= 1:
        return {"sorted_data": radix_data,
                "comparison_numbers": comparison_num,
                "changed_numbers": change_num
                }

    max_value = max(radix_data)
    exp = 1
    while max_value // exp > 0:
        buckets = [[] for _ in range(10)]
        for number in radix_data:
            digit = (number // exp) % 10
            buckets[digit].append(number)

        index = 0
        for bucket in buckets:
            for num in bucket:
                radix_data[index] = num
                index += 1
                change_num += 1

        exp *= 10

    return {"sorted_data": radix_data,
            "comparison_numbers": comparison_num,
            "changed_numbers": change_num
            }

if __name__ == "__main__":
    test_sample = [25, 57, 48, 37, 12, 92, 86, 33]
    result = radix_sort(test_sample)
    print(result)