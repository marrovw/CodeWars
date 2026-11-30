# https://www.codewars.com/kata/56fcfad9c7e1fa2472000034
def evil(n):
    new_n = bin(n)[2::] #bin() переводит десятичное число в двоичное и превращает его в str, первые 2 элемента префикс "0b", его срезаем
    if new_n.count('1') % 2 == 0:
        return "It's Evil!"
    else: 
        return "It's Odious!"