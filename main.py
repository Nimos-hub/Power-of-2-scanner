num=64
ob=bin(num)[2:]
#n&(n-1) Trick
print("For",num,"Binary=",ob)
print("n-1=",num-1)
print("n&(n-1):",num&(num-1))

#Check power of two
if num>0 and num&(num-1)==0:
    print("The number is a power of two.") 
else:
    print("The number is not a power of 2.")

#Check power of four
if num>0 and num&(num-1)==0 and num%3==1:
    print("The number is a power of 4.")
else:
    print("The number is not a power of 4.")

#Check power of 8
# if num>0 and num&(num-1)==0 and num%3==0:
#     print("The number is a power of 8.")
# else:
#     print("The number is not a power of 8.")

def power_8(num):
    if num<=0:
        return False
    while num%8 ==0:
        num//=8
    return num==1
print(power_8(num))
    

#Exponent.
def binary_power(base,exponent):
    answer=1
    while exponent>0:
        if exponent&1:
            answer=answer*base
        base= base*base
        exponent= exponent>>1
    return answer
print(binary_power(2,4))