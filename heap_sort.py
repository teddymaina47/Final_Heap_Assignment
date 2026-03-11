import random

def heapify(arr, n, i, stats):
    largest = i
    left = 2 * i + 1   
    right = 2 * i + 2  

    if left < n:
        stats["comparisons"] += 1  
        if arr[left] > arr[largest]:
            largest = left

    if right < n:
        stats["comparisons"] += 1  
        if arr[right] > arr[largest]:
            largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  
        stats["swaps"] += 1  
        heapify(arr, n, largest, stats)

def heap_sort(arr):
    n = len(arr)
    stats = {"comparisons": 0, "swaps": 0}

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i, stats)

    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        stats["swaps"] += 1  
        heapify(arr, i, 0, stats)

    return stats

if __name__ == "__main__":
    sizes =[1, 2, 3, 4, 5, 10, 250, 999, 9999, 89786, 789300, 1780000]
    
    print("List Size       | Comparisons          | Swaps")
    print("-" * 60)
    
    for size in sizes:
        my_list =[random.randint(1, 1000000) for _ in range(size)]
        results = heap_sort(my_list)
        print(f"{size:<15} | {results['comparisons']:<20} | {results['swaps']}")