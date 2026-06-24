#include <bits/stdc++.h>

using namespace std;

double gcd(double x, double y) {
    if (y == 0) {
        return x;
    }
} else {
    return gcd(y, x%y);
}
}

int main() {
double num1;
cin >> num1;
double num2;
cin >> num2;
cout << gcd(num1, num2);
}
