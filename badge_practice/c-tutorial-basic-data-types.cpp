#include <iomanip>
#include <iostream>
using namespace std;

int main() {
    int integer_value;
    long long long_value;
    char character_value;
    float float_value;
    double double_value;
    cin >> integer_value >> long_value >> character_value >> float_value >> double_value;
    cout << integer_value << '\n' << long_value << '\n' << character_value << '\n';
    cout << fixed << setprecision(3) << float_value << '\n';
    cout << fixed << setprecision(9) << double_value << '\n';
}
