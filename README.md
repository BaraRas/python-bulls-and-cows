# 🐂🐄 Bulls & Cows — konzolová hra  
**Projekt 2 – Engeto Online Python Akademie**

**Autor:** Barbora Rašticová  
**Email:** rasticova.barbora@seznam.cz  
**Soubor:** `bulls_and_cows.py`   

---

## 🎯 Cíl projektu
Cílem je vytvořit konzolovou hru **Bulls & Cows**, ve které:

- počítač vygeneruje tajné **čtyřciferné číslo**
- hráč postupně zadává své tipy
- po každém pokusu program vypíše počet  
  - **bull(s)** → správná číslice na správném místě  
  - **cow(s)** → správná číslice na špatném místě  
- hra skončí po správném uhodnutí tajného čísla  

### Požadavky na tajné číslo:
✔️ 4 číslice  
✔️ všechny číslice **unikátní**  
✔️ nezačíná nulou  

---

## 🎮 Jak hra funguje
1. Program přivítá hráče a zobrazí úvodní text.  
2. Vygeneruje tajné čtyřciferné číslo dle pravidel.  
3. Hráč zadává tipy, které musí být:  
   - přesně **4 číslice**,  
   - bez duplicit,  
   - nezačínající nulou,  
   - obsahující pouze čísla.  
4. Program vypíše bulls a cows dle správnosti pokusu.  
5. Po správném uhodnutí vypíše gratulaci a počet pokusů.

---

## 🧪 Ukázka průběhu hry

```bash
Hi there!
-----------------------------------------------
I've generated a random 4 digit number for you, 
Let's play a bulls and cows game.
-----------------------------------------------
Enter a number:
-----------------------------------------------
>>> 1234
0 bulls , 1 cow
-----------------------------------------------
>>> 6157
1 bull , 1 cow
-----------------------------------------------
>>> 2417
3 bulls , 0 cows
-----------------------------------------------
>>> 2017

Correct, you've guessed the right number
in 4 guesses!
-----------------------------------------------
That's amazing!
```

---

## 🛠️ Použité principy a metody

- práce s funkcemi (rozdělení logiky do menších celků, návratové hodnoty, parametry)
- využití modulu `random` pro generování náhodných hodnot
- podmíněné konstrukce (`if`, `elif`, `else`)
- cykly (`for`, `while`) pro opakované vyhodnocování vstupů
- kontrola správnosti vstupu pomocí vestavěných metod (`isdigit()`, `len()`, `set()`)
- základní práce s řetězci (porovnávání znaků, výpočet shod)
- implementace herní logiky (výpočet *bulls* a *cows*, správná pluralizace výstupu)
- formátovaný textový výstup v konzoli

