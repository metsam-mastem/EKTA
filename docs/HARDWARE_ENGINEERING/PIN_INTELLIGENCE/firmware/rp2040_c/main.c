/*
 * EKTA EPF-Core A bare RP2040 firmware starter.
 * USB CDC JSON-lines, fixed GPIO allowlist, ADC, PWM and AVR UART ping.
 * Not a production safety controller. Hardware test: NOT RUN.
 */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <ctype.h>
#include <stdbool.h>
#include <stdint.h>
#include "pico/stdlib.h"
#include "hardware/adc.h"
#include "hardware/pwm.h"
#include "hardware/uart.h"

#define MAX_LINE 512
#define UART_ID uart1
#define UART_BAUD 9600
static char line_buf[MAX_LINE];
static size_t line_len;

static void safe_outputs(void) {
    gpio_put(2, 0);
    pwm_set_gpio_level(15, 0);
}
static bool json_string(const char *json, const char *key, char *out, size_t cap) {
    char pat[48]; snprintf(pat, sizeof(pat), "\"%s\"", key);
    const char *p = strstr(json, pat); if (!p) return false;
    p = strchr(p + strlen(pat), ':'); if (!p) return false;
    while (*++p && isspace((unsigned char)*p)) {}
    if (*p != '"') return false;
    ++p; size_t n = 0;
    while (*p && *p != '"' && n + 1 < cap) {
        if (*p == '\\' && p[1]) ++p;
        out[n++] = *p++;
    }
    if (*p != '"') return false;
    out[n] = 0; return true;
}
static bool json_int(const char *json, const char *key, long *out) {
    char pat[48]; snprintf(pat, sizeof(pat), "\"%s\"", key);
    const char *p = strstr(json, pat); if (!p) return false;
    p = strchr(p + strlen(pat), ':'); if (!p) return false;
    char *end = NULL; long v = strtol(p + 1, &end, 10);
    if (end == p + 1) return false; *out = v; return true;
}
static bool safe_id(const char *id) {
    if (!id[0] || strlen(id) > 48) return false;
    for (const char *p=id; *p; ++p)
        if (!(isalnum((unsigned char)*p) || *p=='-' || *p=='_')) return false;
    return true;
}
static void reply(const char *id, bool ok, const char *result, const char *error) {
    if (ok) printf("{\"version\":1,\"request_id\":\"%s\",\"ok\":true,\"result\":%s,\"error\":null}\n", id, result ? result : "{}");
    else printf("{\"version\":1,\"request_id\":\"%s\",\"ok\":false,\"result\":null,\"error\":\"%s\"}\n", id, error ? error : "BAD_REQUEST");
}
static void handle(const char *json) {
    char id[49]="none", op[40]="", target[64]=""; long value=0;
    (void)json_string(json,"request_id",id,sizeof(id));
    if (!safe_id(id)) strcpy(id,"invalid");
    if (!json_string(json,"operation",op,sizeof(op))) { safe_outputs(); reply(id,false,NULL,"BAD_REQUEST"); return; }
    (void)json_string(json,"target",target,sizeof(target));
    if (!strcmp(op,"DEVICE.INFO")) {
        reply(id,true,"{\"device\":\"EPF-01\",\"controller\":\"RP2040-RAW\",\"firmware\":\"0.2.0-alpha\",\"hardware_test\":\"NOT_RUN\"}",NULL);
    } else if (!strcmp(op,"PIN.LIST")) {
        reply(id,true,"{\"RP2040:GP2\":{\"mode\":\"output\",\"caps\":[\"GPIO\"]},\"RP2040:GP3\":{\"mode\":\"input\",\"caps\":[\"GPIO\"]},\"RP2040:GP26\":{\"mode\":\"analog\",\"caps\":[\"ADC\"]},\"RP2040:GP15\":{\"mode\":\"pwm\",\"caps\":[\"PWM\"]}}",NULL);
    } else if (!strcmp(op,"DEVICE.STATUS")) {
        adc_select_input(0);
        char r[96];
        snprintf(r, sizeof(r), "{\"gp2\":%d,\"gp3\":%d,\"adc0\":%u}", gpio_get(2), gpio_get(3), adc_read());
        reply(id, true, r, NULL);
    } else if (!strcmp(op,"PIN.READ")) {
        if (!strcmp(target,"RP2040:GP2")) { char r[40]; snprintf(r,sizeof(r),"{\"value\":%d}",gpio_get(2)); reply(id,true,r,NULL); }
        else if (!strcmp(target,"RP2040:GP3")) { char r[40]; snprintf(r,sizeof(r),"{\"value\":%d}",gpio_get(3)); reply(id,true,r,NULL); }
        else if (!strcmp(target,"RP2040:GP26")) { adc_select_input(0); char r[48]; snprintf(r,sizeof(r),"{\"value\":%u,\"bits\":12}",adc_read()); reply(id,true,r,NULL); }
        else { safe_outputs(); reply(id,false,NULL,"UNKNOWN_TARGET"); }
    } else if (!strcmp(op,"PIN.WRITE")) {
        if (!strcmp(target,"RP2040:GP2")) {
            if (!json_int(json,"value",&value) || (value!=0 && value!=1)) { safe_outputs(); reply(id,false,NULL,"OUT_OF_RANGE"); return; }
            gpio_put(2,(uint)value); reply(id,true,value ? "{\"written\":1}" : "{\"written\":0}",NULL);
        } else if (!strcmp(target,"RP2040:GP15")) {
            if (!json_int(json,"duty_u16",&value) || value<0 || value>65535) { safe_outputs(); reply(id,false,NULL,"OUT_OF_RANGE"); return; }
            pwm_set_gpio_level(15,(uint16_t)value); char r[48]; snprintf(r,sizeof(r),"{\"duty_u16\":%ld}",value); reply(id,true,r,NULL);
        } else { safe_outputs(); reply(id,false,NULL,"OP_NOT_ALLOWED"); }
    } else if (!strcmp(op,"AVR.PING")) {
        uart_puts(UART_ID,"PING\n"); absolute_time_t until=make_timeout_time_ms(250); char rx[32]={0}; size_t n=0;
        while (!time_reached(until) && n<sizeof(rx)-1) {
            if (uart_is_readable(UART_ID)) { rx[n++]=(char)uart_getc(UART_ID); rx[n]=0; if (strstr(rx,"AVR:OK")) { reply(id,true,"{\"reply\":\"AVR:OK\"}",NULL); return; } }
            tight_loop_contents();
        }
        reply(id,false,NULL,"TIMEOUT");
    } else if (!strcmp(op,"SYSTEM.SAFE")) {
        safe_outputs(); reply(id,true,"{\"safe\":true}",NULL);
    } else { safe_outputs(); reply(id,false,NULL,"NOT_IMPLEMENTED"); }
}
int main(void) {
    stdio_init_all();
    gpio_init(2); gpio_set_dir(2,GPIO_OUT); gpio_put(2,0);
    gpio_init(3); gpio_set_dir(3,GPIO_IN); gpio_pull_up(3);
    adc_init(); adc_gpio_init(26); adc_select_input(0);
    gpio_set_function(15,GPIO_FUNC_PWM); uint slice=pwm_gpio_to_slice_num(15);
    pwm_set_wrap(slice,65535); pwm_set_clkdiv(slice,1.0f); pwm_set_enabled(slice,true); safe_outputs();
    uart_init(UART_ID,UART_BAUD); gpio_set_function(4,GPIO_FUNC_UART); gpio_set_function(5,GPIO_FUNC_UART);
    while (!stdio_usb_connected()) sleep_ms(20);
    printf("{\"version\":1,\"request_id\":\"boot\",\"ok\":true,\"result\":{\"ready\":true,\"controller\":\"RP2040-RAW\"},\"error\":null}\n");
    for (;;) {
        int ch=getchar_timeout_us(0); if (ch==PICO_ERROR_TIMEOUT) { tight_loop_contents(); continue; }
        if (ch=='\r') continue;
        if (ch=='\n') { line_buf[line_len]=0; if (line_len) handle(line_buf); line_len=0; }
        else if (line_len+1<sizeof(line_buf)) line_buf[line_len++]=(char)ch;
        else { line_len=0; safe_outputs(); reply("none",false,NULL,"BAD_REQUEST"); }
    }
}
