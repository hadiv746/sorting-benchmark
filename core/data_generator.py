import random

def generate_random_list(size, min_value=0, max_value=2000):
    random_list = [random.randint(min_value, max_value) for _ in range(size)]

    return random_list

def generate_batches(size, batch_count=10, min_value=0, max_value=2000):
    batches = [generate_random_list(size, min_value, max_value) for _ in range(batch_count)]

    return batches

if __name__ == "__main__":
    result = generate_batches(20)
    print(result)