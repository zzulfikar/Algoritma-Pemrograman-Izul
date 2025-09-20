#include <iostream>
using namespace std;
int main() {
int array[6] = {5, 12, 7, 3, 15, 8};
int min = array[0];
// Mencari elemen terkecil dalam array
for (int i = 1; i < 6; i++) {
if (array[i] < min) {
min = array[i];
}
}
cout << "Elemen terkecil dalam array: " << min << endl;
return 0;
}