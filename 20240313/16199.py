birth, b_mon, b_day = map(int, input().split())
set_y, set_m, set_d = map(int, input().split())

if (set_m, set_d) >= (b_mon, b_day):
    korean_age = set_y - birth
else:
    korean_age = set_y - birth - 1
    
count_age = set_y - birth + 1
year_age = set_y - birth

print(korean_age)
print(count_age)
print(year_age)