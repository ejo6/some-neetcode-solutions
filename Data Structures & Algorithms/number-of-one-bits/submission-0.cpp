class Solution {
public:
    int hammingWeight(uint32_t n) {
        uint32_t res = 0;
        while (n) {
            // Is last bit 1
            res += (n) % 2;
            // Logical shift right one bit (same as int division by 2, FAST)
            n = n >> 1; 
        } return res;
    }
};
