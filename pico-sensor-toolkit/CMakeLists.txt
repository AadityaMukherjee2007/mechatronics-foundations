cmake_minimum_required(VERSION 3.13)

# Tell CMake to download the SDK automatically if it's missing
set(PICO_SDK_FETCH_FROM_GIT ON)

# Initialize the Pico SDK
include(pico_sdk_import.cmake)

project(pico_sensor_toolkit C CXX ASM)
set(CMAKE_C_STANDARD 11)
set(CMAKE_CXX_STANDARD 17)

# Initialize the SDK
pico_sdk_init()

# Define your executable and add your source files
add_executable(mpu6050_test
    main.c
    sensors/mpu6050.c
)

# Pull in the hardware libraries
target_link_libraries(mpu6050_test
    pico_stdlib
    hardware_i2c
)

# Tell CMake to output the .uf2 file for flashing
pico_add_extra_outputs(mpu6050_test)

pico_enable_stdio_usb(mpu6050_test 1)
pico_enable_stdio_uart(mpu6050_test 0)