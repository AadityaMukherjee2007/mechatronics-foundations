#ifndef MPU6050_H
#define MPU6050_H

#include "hardware/i2c.h"

#define MPU6050_ADDR 0x68
#define PWR_MGMT_1   0x6B
#define ACCEL_XOUT_H 0x3B

void mpu6050_init(i2c_inst_t *i2c);
void mpu6050_read_accel(i2c_inst_t *i2c, int16_t accel[3]);

#endif