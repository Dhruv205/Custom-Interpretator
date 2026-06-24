#include <bits/stdc++.h>

using namespace std;

bool is_palindrome(double n) {
    double rev;
    double cpy;
    cpy = n;
    while (n) {
        rev = (rev * 10) + (n % 10);
        n //= 10;
    }
    return rev == cpy;
}

int main() {
    double n;
    cout << "Enter a positive number: ";
    cin >> n;
    if (n < 0) {
        cout << "The number must be positive" << endl;
    }
} else if (is_palindrome(n)) {
    cout << n << " is a palindrome" << endl;
}
} else {
cout << n << " is not a palindrome" << endl;
}
}
