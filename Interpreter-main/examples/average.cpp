#include <bits/stdc++.h>

using namespace std;

double avg(std::vector<double> a, double i) {
    if (i == 0) {
        return a.at(0);
    }
    return (avg(a, i - 1) * i + a.at(i)) / (i + 1);
}

int main() {
    std::vector<double> a;
    double n;
    double t;
    cin >> n;
    for i of range(n) start;
    cin >> t;
    a.push(t);
}
cout << round(avg(a, n - 1), 1) << endl;
}
