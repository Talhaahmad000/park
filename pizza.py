pizza=input("which pizza do u want s for small , m for medium and l for large");
bill=0;


if (pizza=='s') or (pizza=='S'):
 print("small pizza is of 250 rp")
 bill=250;

elif(pizza=='m') or (pizza =='M'):
 print("medium pizza of 500 rp")
 bill=500;

elif(pizza=='l') or ( pizza=='L'):
 print("large pizza of 1000 rp")
 bill=1000;

choice=input("do u want to add topping y/n")
if(choice=='y') or (choice =="Y"):
   print("for peporoni 50 rp for mashroom 100 rp and for extra cheese 150 rp");
   toping=input("enter ur toping")
   if(toping=='peporoni'):
      bill=bill+50;
      print("peporoni has been added");
   elif(toping=='mashroom'):
      bill=bill+100;
      print("mashroom has been added");
   elif(toping=='cheese'):
      bill=bill+150;
      print("extra cheese has been added");
elif(choice=="n") or (choice=='N'):
   print("no toping needed")
print("ur total bill",bill);