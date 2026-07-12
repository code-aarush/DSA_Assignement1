package algorithms.bucket;

import java.util.ArrayList;
import java.util.Collections;

public class BucketSort {

    public static void bucketSort(int[] arr) {
        int n = arr.length;
        if (n <= 0) {
            return;
        }

        @SuppressWarnings("unchecked")
        ArrayList<Integer>[] buckets = new ArrayList[n];

        for (int i = 0; i < n; i++) {
            buckets[i] = new ArrayList<>();
        }

        int maxVal = arr[0];
        for (int num : arr) {
            if (num > maxVal) {
                maxVal = num;
            }
        }
        maxVal = Math.max(maxVal, 1);

        for (int i = 0; i < n; i++) {
            int bucketIndex = (int) ((arr[i] / (double) (maxVal + 1)) * n);
            bucketIndex = Math.min(Math.max(bucketIndex, 0), n - 1);
            buckets[bucketIndex].add(arr[i]);
        }

        for (int i = 0; i < n; i++) {
            Collections.sort(buckets[i]);
        }

        int index = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < buckets[i].size(); j++) {
                arr[index++] = buckets[i].get(j);
            }
        }
    }
}
