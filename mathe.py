MIN_X=-3
MAX_X=3
MIN_Y=-3
MAX_Y=3
f_total=0
no_result_count=0
for x in range(MIN_X,MAX_X+1):
    for y in range(MIN_Y,MAX_Y+1):
        if x+y!=0:
            f=(x*2)+(y*3)-(4*x*y)+5/(x+y)
            f_total+=f
            print(f"f({x},{y})={f}")
        else:
            print(f"There is no result for f({x},{y})!")
            no_result_count+=1
print(f"Average of all possible values of the function:")    



