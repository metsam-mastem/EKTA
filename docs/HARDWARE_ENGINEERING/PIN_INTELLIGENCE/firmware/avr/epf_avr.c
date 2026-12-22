/* EPF-01A AVR auxiliary firmware.
 * Target: ATmega8A DIP-28, avr-gcc.
 * UART: 9600 baud, 8N1. F_CPU and fuses must match real clock.
 * Compile and hardware test: NOT RUN.
 */
#ifndef F_CPU
#define F_CPU 1000000UL
#endif
#include <avr/io.h>
#include <avr/wdt.h>
#include <util/delay.h>
#include <stdint.h>

#define BAUD 9600UL
/* Double-speed UART gives a practical divisor at the default 1 MHz clock. */
#define UBRR_VALUE ((F_CPU / (8UL * BAUD)) - 1UL)

static void uart_init(void) {
    UCSRA = (1 << U2X);
    UBRRH = (uint8_t)(UBRR_VALUE >> 8);
    UBRRL = (uint8_t)(UBRR_VALUE & 0xFF);
    UCSRB = (1 << RXEN) | (1 << TXEN);
    UCSRC = (1 << URSEL) | (1 << UCSZ1) | (1 << UCSZ0);
}
static void uart_putc(char c) {
    while (!(UCSRA & (1 << UDRE))) { }
    UDR = c;
}
static void uart_puts(const char *s) {
    while (*s) uart_putc(*s++);
}
static char uart_getc(void) {
    while (!(UCSRA & (1 << RXC))) { }
    return UDR;
}
int main(void) {
    DDRB = 0x00; DDRC = 0x00; DDRD = 0x00;
    wdt_enable(WDTO_2S);
    uart_init();
    uart_puts("AVR:READY\n");
    for (;;) {
        wdt_reset();
        if (UCSRA & (1 << RXC)) {
            char c = uart_getc();
            if (c == 'P') {
                char i = uart_getc();
                char n = uart_getc();
                char g = uart_getc();
                if (i == 'I' && n == 'N' && g == 'G') {
                    (void)uart_getc();
                    uart_puts("AVR:OK\n");
                }
            }
        }
        _delay_ms(1);
    }
}
