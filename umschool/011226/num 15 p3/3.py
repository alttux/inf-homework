# c = 0
# for A in range(1, 1000):
#     if all( ((x > 15) <= (x*y + 10*x >= A)) and ((y*x + y > A) <= (y >= 1)) for x in range(1, 500) for y in range(1, 500)):
#         c+=1
#
# print(c)

def func(x, y, A):

    return ((x > 15) <= (x * y + 10 * x >= A)) and ((y * x + y > A) <= (y >= 1))

cnt = 0

for A in range(0, 1000):

    flag = True

    for x in range(0, 1000):

        for y in range(0, 1000):

            if func(x, y, A) == False:

                flag = False

                break

        if flag == False:

            break

    if flag == True:

        cnt += 1

print(cnt)