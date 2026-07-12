#include <algorithm>
#include <vector>

void bucketSort(std::vector<int>& arr, int n) {
    if (n <= 0) {
        return;
    }

    int max_val = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] > max_val) {
            max_val = arr[i];
        }
    }

    std::vector<std::vector<int>> buckets(n);

    for (int i = 0; i < n; i++) {
        int bucket_idx = (arr[i] * n) / (max_val + 1);
        buckets[bucket_idx].push_back(arr[i]);
    }

    for (int i = 0; i < n; i++) {
        std::sort(buckets[i].begin(), buckets[i].end());
    }

    int index = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < static_cast<int>(buckets[i].size()); j++) {
            arr[index++] = buckets[i][j];
        }
    }
}
