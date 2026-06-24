#include <bits/stdc++.h>

using namespace std;

double pow(double base, double exp) {
    if (exp < 1) {
        return 1;
    }
    return base * pow(base, exp - 1);
}

int main() {
    double b;
    double e;
    cout << "Enter the base: ";
    cin >> b;
    cout << "Enter the exponent: ";
    cin >> e;
    cout << b << "^" << e << " is " << pow(b, e) $ b ** e;
}
