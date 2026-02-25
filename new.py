# a child book a ride in park
height=int(input("enter ur height in meter"));
age=int(input("enter ur age "));
bill=0;
if(height>=3):
    print("go for ride height wise ");
    if(age<12):
        bill=100;
        print("pay 100");
    elif(age<18):
        bill=150;
        print("pay 150");
    elif(age<22):
        bill=200;
        print("pay 200");
        print("u want a photo or not for yes press 'y' otherwise 'n'");
        ch=input("enter ur choice for ride");
        if(ch=='y'):
           print("pay 50 more rp");
           bill=bill+50;
           print("total bill",bill);
    else:
        print("not eligible for ride");
        



else:
    print("not eligible for ride");