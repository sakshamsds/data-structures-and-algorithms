class Solution {
    public int minimumBuckets(String hamsters) {
        int N = hamsters.length();
        int buckets = 0;
        int prevBucketIdx = -2;
        int i = 0;
        while (i < N) {
            if (hamsters.charAt(i) == '.' || prevBucketIdx == i - 1) {
                i++;
                continue;
            }
            boolean rightBlocked = i + 1 == N || hamsters.charAt(i + 1) == 'H';
            boolean leftBlocked = i == 0 || hamsters.charAt(i - 1) == 'H';
            if (leftBlocked && rightBlocked) return -1;

            if (rightBlocked) {
                prevBucketIdx = i - 1;
            } else {
                // greedily place on right
                prevBucketIdx = i + 1;
            }
            buckets++;
            i++;
        }
        return buckets;
    }
}