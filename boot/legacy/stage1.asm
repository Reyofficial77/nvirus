; NVirus - stage 1 boot sector
; nasm -f bin stage1.asm -o stage1.bin
BITS 16
ORG 0x7C00

S2_SEG equ 0x0000
S2_OFF equ 0x8000
S2_LBA equ 2
S2_CNT equ 8

start:
    cli
    xor ax, ax
    mov ds, ax
    mov es, ax
    mov ss, ax
    mov sp, 0x7C00
    sti
    mov [drive], dl
    mov [0x0500], dl          ; hand the boot drive to stage 2

    mov si, dap
    mov ah, 0x42
    mov dl, [drive]
    int 0x13
    jc  .fail
    jmp S2_SEG:S2_OFF

.fail:
    mov si, m_err
    call puts
.h: hlt
    jmp .h

puts:
    lodsb
    or al, al
    jz .d
    mov ah, 0x0E
    mov bx, 0x0007
    int 0x10
    jmp puts
.d: ret

drive: db 0
dap:   db 16, 0
       dw S2_CNT
       dw S2_OFF
       dw S2_SEG
       dq S2_LBA
m_err: db "NVirus: disk read error", 13, 10, 0

times 0x1B0-($-$$) db 0
db 'NVI'                      ; presence marker for idempotency
times 446-($-$$) db 0