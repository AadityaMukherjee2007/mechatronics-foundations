#include "mpu6050.h"
#include "pico/stdlib.h"

void mpu6050_init(i2c_inst_t *i2c)
{
    uint8_t buf[] = {PWR_MGMT_1, 0x00};
    i2c_write_blocking(i2c, MPU6050_ADDR, buf, 2, false);
}

void mpu6050_read_accel(i2c_inst_t *i2c, int16_t accel[3])
{
    uint8_t val = ACCEL_XOUT_H;
    uint8_t buffer[6];

    i2c_write_blocking(i2c, MPU6050_ADDR, &val, 1, true);
    i2c_read_blocking(i2c, MPU6050_ADDR, buffer, 6, false);

    accel[0] = (buffer[0] << 8) | buffer[1]; // X-axis
    accel[1] = (buffer[2] << 8) | buffer[3]; // Y-axis
    accel[2] = (buffer[4] << 8) | buffer[5]; // Z-axis
}