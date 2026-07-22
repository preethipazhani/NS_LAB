#include <stdio.h>
#include <string.h>

int main() {
    char buffer[10];    // small buffer
    int secret = 0;     // a variable we try to protect

    printf("Enter some text: ");
    gets(buffer);       // vulnerable function (unsafe)

    printf("\nYou entered: %s\n", buffer);
    printf("Secret value: %d\n", secret);

    if (secret == 12345) {
        printf("✅ Buffer Overflow Successful! Secret value changed!\n");
    } else {
        printf("❌ Normal Execution. Secret not changed.\n");
    }

    return 0;
}
