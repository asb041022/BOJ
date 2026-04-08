import sys

n = list(map(int, list(sys.stdin.readline().strip())))

if len(n) <= 1:
    print('◝(⑅•ᴗ•⑅)◜..°♡ 뀌요미!!')

else:
    diff = n[0] - n[1]
    for i in range(len(n) - 1):
        if n[i] - n[i+1] != diff:
            print('흥칫뿡!! <(￣ ﹌ ￣)>')
            break
    else:
        print('◝(⑅•ᴗ•⑅)◜..°♡ 뀌요미!!')