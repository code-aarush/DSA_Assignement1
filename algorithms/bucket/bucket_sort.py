def bucket_sort(arr):
    n = len(arr)
    if n <= 0:
        return

    buckets = [[] for _ in range(n)]

    for num in arr:
        bucket_index = int(num / (max(arr) + 1) * n)
        buckets[bucket_index].append(num)

    for bucket in buckets:
        bucket.sort()

    index = 0
    for bucket in buckets:
        for num in bucket:
            arr[index] = num
            index += 1
