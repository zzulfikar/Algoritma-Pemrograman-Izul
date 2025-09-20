#include <iostream>
using namespace std;
int main() {
int array[6] = {5, 12, 7, 3, 15, 8};
int max = array[0];
// Mencari elemen terbesar dalam array
for (int i = 1; i < 6; i++) {
if (array[i] > max) {
max = array[i];
}
}
cout << "Elemen terbesar dalam array: " << max << endl;
return 0;
}