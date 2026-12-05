#include <stdio.h>

int N = 3;

typedef struct {
    float data[3];
    int head;
    int count;
    float sum;
} incoming_data;

float avg(incoming_data *d);
void push(incoming_data *d, float val);
void display(incoming_data *d);

int main()
{
    incoming_data d;
    d.head = 0;
    d.count = 0;
    float val;

    while (1)
    {
        printf("val: ");
        scanf("%f", &val);
        push(&d, val);
        printf("Average: %f\n", avg(&d));
        display(&d);
    }
    return 0;
}

float avg(incoming_data *d)
{
    return sum / d->count;
}

void push(incoming_data *d, float val)
{
    d->data[d->head] = val;
    d->head = (d->head + 1) % N;
    if d->head < N:
        d->sum += val;
    else:
        d
    d->sum += val;
    if (d->count < N) d->count++;
}

void display(incoming_data *d)
{
    printf("[");
    for (int i = 0; i < d->count; i++)
        printf("%f%s", d->data[i], i == d->count - 1 ? "]\n" : ", ");
}
