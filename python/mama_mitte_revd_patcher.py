# mama_mitte_revd_patcher.py
# patching documentation and script for Mama Mitte
# Created by BgOnE - https://github.com/xBgOnEx
# https://github.com/xBgOnEx/Mama-Mitte-Patch

import os

def patch_rom(rom_path, output_path):
    if not os.path.exists(rom_path):
        print(f"❌ Error: Not found '{rom_path}'")
        return False

    with open(rom_path, 'rb') as f:
        rom_data = bytearray(f.read())

    buscar_ca = b'\xEB\x04\xE4\xCA\xA8\x80\x74\xFA'
    reemplazar_ca = b'\xEB\x06\xE4\xCA\xA8\x80\x74\xFA'
    
    ocurrencias = rom_data.count(buscar_ca)
    if ocurrencias > 0:
        rom_data = rom_data.replace(buscar_ca, reemplazar_ca)
        print(f"Port $CA: {ocurrencias} hardware loops were modified.")
    else:
        print("Warning: No patterns for port $CA were found.")

    offset_bypass1 = 0x40228
    if offset_bypass1 + 2 <= len(rom_data):
        if rom_data[offset_bypass1:offset_bypass1+2] == b'\x74\x05':
            rom_data[offset_bypass1:offset_bypass1+2] = b'\xEB\x05'
            print(f"Bypass 1 (EEPROM): Applied in offset 0x{offset_bypass1:X}")
        else:
            print(f"Warning: Bypass 1 the offset does not match 0x{offset_bypass1:X}")
    else:
        print(f"Error: Offset 0x{offset_bypass1:X} outside the file range")

    offset_bypass2 = 0x5E73A
    if offset_bypass2 + 2 <= len(rom_data):
        if rom_data[offset_bypass2:offset_bypass2+2] == b'\x74\x40':
            rom_data[offset_bypass2:offset_bypass2+2] = b'\xEB\x40'
            print(f"Bypass 2 (Swan ID): Applied in offset 0x{offset_bypass2:X}")
        else:
            print(f"Warning: Bypass 2 the offset does not match 0x{offset_bypass2:X}")
    else:
        print(f"Error: Offset 0x{offset_bypass2:X} outside the file range")

    with open(output_path, 'wb') as f:
        f.write(rom_data)
    print("¡ROM successfully patched!")
    return True

if __name__ == "__main__":
    rom_path = "MamaMitteRevD.wsc"
    output_path = "MamaMitteRevD_Patched.wsc"
    
    patch_rom(rom_path, output_path)