#include "SortVerifier.h"

bool SortVerifier::isSorted(const std::vector<int>& values) {
    for (size_t index = 1; index < values.size(); index++) {
        if (values[index - 1] > values[index]) {
            return false;
        }
    }

    return true;
}
