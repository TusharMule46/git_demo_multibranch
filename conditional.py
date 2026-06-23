#a=2+6
# if(a>5):
#     print("greater")
# else:
#     print("lesser")       
# num=int(input("enter the num: "))

# for i in range (0,5):
#     age=int(input("enter the age: "))
#     if(age>=18):
#         print("eligeble for votting")
#     else:
#          print("not eligible for votting")    

#to print the area of rectangle ,circle,triangle
def cal_areaof_rectangle(length,width) :
    area=length*width
    return area

def cal_areaof_triangle(height,breath):
    area1=0.5*height*breath
    return area1
def cal_areaof_circle(r):
    area2=3.14*r*r
    return area2
b="yes"
while(b=="yes"):
    choice=float(input("enter ypor choice\n1.rectangle\n2.triangle\n3.circle\n"))
    if(choice==1):
        length=float(input("enter the length: "))
        width=float(input("enter the width: "))
        print("the area of rectangle is",cal_areaof_rectangle(length,width))
        b=input("enter yes of new choice else no")
    elif(choice==2):
        height=float(input("enter the height: "))
        breath=float(input("enter the breath: "))
        print("the area of triangle is",cal_areaof_triangle(height,breath))
        b=input("enter yes of new choice else no") 
    elif(choice==3):
        r=float(input("enter the radius of circle: "))
        print("the radius of circle is",cal_areaof_circle(r))
        b=input("enter yes of new choice else no")   
    else:
        print("pleas enter valid choice")        