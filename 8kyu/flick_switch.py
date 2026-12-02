# https://www.codewars.com/kata/64fbfe2618692c2018ebbddb
def flick_switch(lst):
    new_lst = []
    flag = True
    for i in lst:
        if i == 'flick':
            flag = not flag
        new_lst.append(flag)
    return new_lst