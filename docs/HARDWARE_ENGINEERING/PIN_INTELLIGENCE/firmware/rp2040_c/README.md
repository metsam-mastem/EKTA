# Bare RP2040 C SDK Firmware

Target: EPF-Core A with bare RP2040 QFN-56. This is separate from the Pico MicroPython bring-up firmware.

## Toolchain
Raspberry Pi Pico SDK 2.x, CMake, Ninja/Make and ARM GNU Embedded toolchain.

## Build
~~~bash
git clone --depth 1 --branch 2.2.0 --recurse-submodules https://github.com/raspberrypi/pico-sdk.git
export PICO_SDK_PATH="$PWD/pico-sdk"
cmake -S . -B build -DPICO_SDK_PATH="$PICO_SDK_PATH" -DPICO_BOARD=pico -G Ninja
cmake --build build
~~~

The SDK board profile 'pico' is used as a known RP2040 toolchain profile for compilation only; the physical EPF-Core board is custom. Verify flash size/boot stage configuration against the selected QSPI part before release. Program build/epf_core.uf2 through BOOTSEL or use SWD.

## Pin assignment
GP2 status LED; GP3 button; GP4/GP5 UART1 to AVR; GP15 PWM; GP26 ADC0; USB CDC EPCP transport.

## Limitations
The small JSON key scanner supports only the fixed bring-up command set. It is not a general JSON parser and must not be exposed to untrusted network input. Replace it with a fully validated parser before expanding EPCP. Hardware test status: NOT_RUN.
