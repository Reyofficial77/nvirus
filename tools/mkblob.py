import os
s1 = open('build/stage1.bin','rb').read()
s2 = open('build/stage2.bin','rb').read()
assert len(s1) == 446, len(s1)
assert len(s2) <= 4096, len(s2)
s2 += b'\x00' * (4096 - len(s2))
efi = b''
if os.path.exists('build/NVirus.efi'):
    efi = open('build/NVirus.efi','rb').read()

def arr(n, d):
    o = f"static const unsigned char {n}[{max(len(d),1)}] = {{\n"
    for i in range(0, len(d), 16):
        o += "  " + ",".join(f"0x{b:02X}" for b in d[i:i+16]) + ",\n"
    return o + "};\n"

open('build/mbr_blob.h','w').write("#pragma once\n" + arr('STAGE1', s1) + arr('STAGE2', s2))
open('build/efi_blob.h','w').write("#pragma once\n" + arr('EFI_BLOB', efi))
print("blobs ok", len(efi))