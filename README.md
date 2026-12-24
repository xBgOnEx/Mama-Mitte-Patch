# Mama Mitte (Fixed)
Software that comes with an exclusive WonderSwan Crystal, bundled with a Scale to track the health of a pregnant woman and her child.

Patch Eeprom+SwanID+Bascule Skip for emulators.

## Version 1 (Original) REV D
CRC: 867A8A3F
* **Bypass 1 (EEPROM 0x1234):**
  - Offset físico: 40224->40228
  - Original: 74 05 (JZ +$05)
  - Modificado: EB 05 (JMP +$05)
* **Bypass 2 (Swan ID):**
  - Offset físico: 5E73A
  - Original: 74 40 (JZ +$40)
  - Modificado: EB 40 (JMP +$40)
* **Bypass 3 (Bucle Báscula Puerto $CA):**
  - Reemplazo masivo (14->19 ocurrencias):
    Buscar:    EB 04 E4 CA A8 80 74 FA
    Reemplazar: EB 06 E4 CA A8 80 74 FA

## Version 1 (Original) REV D
   ![Title screen](images/title-revd.png)


## Version 2 (Original)
CRC: F366172E
* **Bypass 1 (EEPROM 0x1234):**
  - Offset físico: 40224->40228
  - Original: 74 05 (JZ +$05)
  - Modificado: EB 05 (JMP +$05)
* **Bypass 2 (Swan ID):**
  - Offset físico: 5E824
  - Original: 74 40 (JZ +$40)
  - Modificado: EB 40 (JMP +$40)
* **Bypass 3 (Bucle Báscula Puerto $CA):**
  - Reemplazo masivo:(19 ocurrencias)
    Buscar:    EB 04 E4 CA A8 80 74 FA
    Reemplazar: EB 06 E4 CA A8 80 74 FA

## Version 2 (Original)
   ![Title screen](images/title.png)
