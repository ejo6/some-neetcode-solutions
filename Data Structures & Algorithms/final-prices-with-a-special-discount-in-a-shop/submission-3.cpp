class Solution {
public:
    vector<int> finalPrices(vector<int>& prices) {
        std::vector<int> res(prices);
        std::stack<int> s;

        for (int i = 0; i < prices.size(); i++) {
            while (s.size() != 0 && prices[s.top()] >= prices[i]) {
                int j = s.top();
                s.pop();
                res[j] = prices[j] - prices[i];
            }
            s.push(i);
        }
        return res;

    }
};
