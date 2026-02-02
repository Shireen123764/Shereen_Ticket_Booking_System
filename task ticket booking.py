print(" welcome to flight booking system ")
print("select Route")
print("1 domistic \n2. ineternational")
route = int(input("Enter choice: "))

if route==1:
    base_fare=10000
else:
    if route ==2:
        base_fare=30000 
    
        
        
print("select travel date")
print("1.peak \n 2.off peak")
travel_date= int(input(" enter choice"))

if travel_date==1:
    base_fare = base_fare + 5000
else:
    base_fare = base_fare
    
print("select travel class")
print("1 economy \n2. busnisse \n3.first class")
travel_class=int(input("enter choice"))

if travel_class == 1:
    fare = base_fare
else:
    if travel_class == 2:
        fare = base_fare + 8000
    else:
       if travel_class == 3:
        fare = base_fare + 15000    


print("select passenger type")
print("1 adult \n2. child \n3.Infant")
passenger=int(input("enter choice"))

if passenger == 1:
    final_fare = fare
else:
    if passenger == 2:
        final_fare = fare - 3000
    else:
        if passenger == 3:
           final_fare = fare - 8000         
#step 5
 
print("additional service")
# print("1 baggage \n2. meal \n3.seat \n4.none")
service=int(input("Do you want to add extra services ?\n 1 baggage \n2. meal \n3.seat \n4.none: "))

if service == 1:
    final_fare = final_fare + 2000
else:
    if service == 2:
       final_fare = final_fare + 1500
    else:
        if service == 3:
           final_fare = final_fare + 1000
        else:
           if service == 4:
              final_fare = final_fare
    

if route ==1:
    point= final_fare // 150
    
else:
   if route ==2:
    point= final_fare // 100 
    
print("\n----- Final Bill -----")
print(f"Total Fare:", {final_fare}, "PKR,", "Frequent Flyer Miles:", {point})
   
    
     
    
