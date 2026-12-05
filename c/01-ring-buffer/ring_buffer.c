#include <stdio.h>

int n = 5, top = 0;

float avg(float *arr);
void push(float *arr, float val);
void display(float *arr);

int main()
{
    float data[n];
    float val;

    while (1)
    {
        printf("val: ");
        scanf("%f", &val);

        push(data, val);
        printf("Average: %f\n", avg(data));
        display(data);
    }

    return 0;
}

float avg(float *arr)
{
    float sum = 0;
    for (int i = 0; i < top; i++)
    {
        sum += *(arr + i);
    }
    printf("sum = %f, top = %d\n", sum, top);
    return sum / top;
}

void push(float *arr, float val)
{
    if (top < n)
        top++;
    
    for (int i = top - 1; i >= 0; i--)
    {
        printf("%f %f\n", *(arr+1+i), *(arr+i));
        *(arr + i + 1) = *(arr + i);    
    }
    *arr = val;
}

void display(float *arr)
{
    printf("[");
    for (int i = 0; i < top; i++)
    {
        printf("%f%s", *(arr + i), i == top - 1 ? "]\n" : ", ");
    }
}
