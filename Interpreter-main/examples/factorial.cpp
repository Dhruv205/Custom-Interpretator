#include <bits/stdc++.h>

using namespace std;

double f(double n) {
    if (n == 0) {
        return 1;
    }
    return n * f(n - 1);
}

int main() {
    double fact;
    cin >> fact;

    cout << fact << "! = " << f(fact) << endl;
}
