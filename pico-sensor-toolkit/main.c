#include <stdio.h>
#include "pico/stdlib.h"
#include "hardware/i2c.h"
#include "sensors/mpu6050.h"

#define ONE_G 16384.0
#define X_OFFSET -1384
#define Y_OFFSET -76
#define Z_OFFSET 578

float percentage_error(int16_t val);
int16_t max(int16_t a, int16_t b, int16_t c);

int main()
{
    stdio_init_all();

    sleep_ms(2000); 
    printf("USB Serial connection established!\n");

    i2c_init(i2c0, 400 * 1000);

    gpio_set_function(4, GPIO_FUNC_I2C);
    gpio_set_function(5, GPIO_FUNC_I2C);
    gpio_pull_up(4);
    gpio_pull_up(5);

    mpu6050_init(i2c0);

    int16_t acceleration[3];

    while (1) 
    {
        mpu6050_read_accel(i2c0, acceleration);
        // printf("X: %d | Y: %d | Z: %d\n", acceleration[0], acceleration[1], acceleration[2]);
        // printf("Percentage Error: %f%%\n", percentage_error(max(acceleration[0], acceleration[1], acceleration[2])));
        // acceleration[0] += X_OFFSET;
        // acceleration[1] += Y_OFFSET;
        // acceleration[2] += Z_OFFSET;

        printf("%d,%d,%d,%f\n", acceleration[0], acceleration[1], acceleration[2], percentage_error(max(acceleration[0], acceleration[1], acceleration[2])));
        sleep_ms(100);
    }
}

float percentage_error(int16_t val)
{
    if (val < 0) {
        val = val * (-1);
    }

    float error = ((val - ONE_G) / ONE_G) * 100;

    if (error < 0) {
        error = error * (-1);
    }
    return error;
}

int16_t max(int16_t a, int16_t b, int16_t c)
{
    if (a < 0) a = a * -1;
    if (b < 0) b = b * -1;
    if (c < 0) c = c * -1;

    if (a > b)
        if (a > c)
            return a;
        else
            return c;
    else 
        if (b > c)
            return b;
        else
            return c;
}