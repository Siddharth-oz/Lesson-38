num=int(input("Enter a number : "))
sum=0
a=num
while a>0:
    sum=sum+((a%10)**3)
    a=a//10
if sum==num:
    print("It is an armstrong number!!🤓Nerd!!")
else:
    print("It is not an armstrong number!!😱")