package utilities.java;

public class SortVerifier {
    public static boolean isSorted(int[] values) {
        for (int index = 1; index < values.length; index++) {
            if (values[index - 1] > values[index]) {
                return false;
            }
        }

        return true;
    }
}
