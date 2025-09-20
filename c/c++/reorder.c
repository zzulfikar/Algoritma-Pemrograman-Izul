#include <stdio.h>
int main() {
int array[5] = {1, 2, 3, 4, 5};
// Membalik urutan array
printf("Array dibalik: ");
for (int i = 4; i >= 0; i--) {
printf("%d ", array[i]);
}
printf("\n");
return 0;
}