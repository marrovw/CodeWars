# https://www.codewars.com/kata/576b93db1129fcf2200001e6
def sum_array(arr):
    if type(arr) == list:
        new_arr = sorted(arr)
        return sum(new_arr[1:-1])
    else:
        return 0