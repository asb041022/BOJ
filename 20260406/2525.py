h,m = map(int, input().split())
timer = int(input())

ma=m+timer

h += timer//60 #몫
m += timer%60 #나머지

if m >= 60:
    h += 1
    m -= 60
if h >= 24:
    h -= 24
print(h, m)





# h,m = map(int, input().split())
# timer = int(input())

# ma=m+timer

# if h==23:
#     if ma>=60:
#         rh = (ma//60)+h-24
#         rm = ma%60
#     else:
#         rh = h
#         rm = ma
# else: #h<23
#     if ma>=60:
#         rh = (ma//60)+h
#         rm = ma%60
#     else:
#         rh = h
#         rm = ma




