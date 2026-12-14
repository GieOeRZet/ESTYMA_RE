# Dekompilacja w Ghidrze (headless)
Ghidra 11.4 PUBLIC (pobrana z GitHub releases), Java 21. Import surowego pliku: `-loader BinaryLoader -loader-baseAddr 0x08010000 -processor "ARM:LE:32:Cortex"`.
Kolejnosc: 1) `analyzeHeadless <proj> estyma -import FW2213TK.bin ...` (autoanaliza), 2) `Seed2.py seeds.txt` (wymusza funkcje w seedach: wektory, `push..lr` z katalogu, wskazniki Thumb w danych), 3) `ApplyNames.py docs/nazwy_funkcji.tsv`, 4) `SeedAndDecompile.py seeds.txt out.c` (dekompilacja wszystkich funkcji do jednego pliku).
Wynik: `docs/dekompilacja/FW2213TK_ghidra.c` (do wglądu; nazwy zmienne generowane, `FUN_<adres>`; nazwy z `docs/nazwy_funkcji.tsv`).
