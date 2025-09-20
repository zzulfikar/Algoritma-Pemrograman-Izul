#include <iostream>
using namespace std;
int main() {
int array[7] = {1, 2, 3, 4, 5, 6, 7};
int odd_count = 0;
// Menghitung jumlah elemen ganjil
for (int i = 0; i < 7; i++) {
if (array[i] % 2 != 0) {
odd_count++;
}
}
cout << "Jumlah elemen ganjil dalam array: " << odd_count << endl;
return 0;
}
