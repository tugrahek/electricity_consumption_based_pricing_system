def power(base,exponent):
    if exponent == 0: #base case
        return 1
    else: # recursion case
        return base * power (base,exponent-1)
    



        