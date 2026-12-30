a = input("enter number: ")
print(f"multiplication table of {a} is:")
try:
    for i in range(1, 11):
        print(f"{a} x {i} = {int(a) * i}")
except:
    print("Please enter a valid number.")
print("Program completed.")
print("Thank you for using the multiplication table generator.")

#try:num=int(input("Enter a number: "))
#a = [6,3]
#print(a[num])
#except ValueError:
#  #  print("Invalid input. Please enter a valid integer.")
#except IndexError:
#    print("Index out of range. Please enter a valid index.")    
