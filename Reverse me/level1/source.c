#include <stdio.h>
#include <string.h>

int main()
{
    char input[30];
    printf("Please enter key: ");
    scanf("%s", input);

    if (strcmp(input, "__stack_check") == 0)
        printf("Good Job.\n");
    else
        printf("Nope.\n");
    return (0);
}