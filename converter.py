# def converter(usd_value):
#     inr_value=usd_value*84
#     print(usd_value,"usd =" ,inr_value,"INR")
# converter(4)    
def sum(n):
    if(n==0 ):
     return 0
    else:
    
     return sum(n-1)+n
print(sum(5))      