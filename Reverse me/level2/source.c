#include <stdio.h>
#include <string.h>
#include <stdlib.h>

int main(void)
{
    char input[30];
    char s[9];
    int ascii;
    int buffer_index = 1;

    printf("Please enter key: ");
    scanf("%23s", input);
    if (input[0] != '0' || input[1] != '0')
      return (puts("Nope."));
    fflush(stdin);
    memset(s, 0, sizeof(s));
    int position = 3;
    s[0] = 'd';
    while (1)
    {
      if (buffer_index >= 8)
        break;
      char tmp[4] = {0};
      tmp[0] = input[position - 1];
      tmp[1] = input[position];
      tmp[2] = input[position + 1];
      ascii = atoi(tmp);
      s[buffer_index] = (char)ascii;
      position +=3;
      buffer_index++;
    }

    s[buffer_index] = '\0';
    if (strcmp(s, "delabere") == 0)
        printf("Good Job.\n");
    else
        printf("Nope.\n");
    return (0);
}