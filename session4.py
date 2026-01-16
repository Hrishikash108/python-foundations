# temp = int(input("Temperature: "))
# if temp < 32: 
#     print("Freezing weather, wear clothes") 
# elif temp < 65: 
#     print("Okay, sounds cool!!!") 
# else: 
#     print("Warm, Hot weather enjoy the ocean beach!") 

# age = int(input("Age: "))
# has_id = input("Do you have ID (yes/no)? ").lower()

# if age >= 18:
#     if has_id == "yes":
#         print("Access granted ✅")
#     else:
#         print("Bring your ID ❌")
# else:
#     print("Too young ❌")

# x = 1
# while x <= 5:
#     print("Okay not reached more than 5", x)
#     x += 1

# text = input("Enter a whole number: ").strip()
# while not text.isdigit():
#     text = input("Not a whole number. Try again: ").strip()
# num = int(text)
# print("You entered:", num)

# nums = [] 
# for i in range(5): 
#     nums.append(i)
# print(nums) 

# for i in range(1, 11):
#     if i == 3:
#         continue
#     if i == 7:
#         break
#     print(i)

# numbers = [5, 120, 8, 20, 3]
# for n in numbers:
#     if n > 50:
#         print(n)

shopping = []

while True:
    item = input("Enter item (or done): ").strip()
    if item.lower() == "done":
        break
    if item == "":
        print("Empty item ignored.")
        continue
    shopping.append(item)

print("Your list:", shopping)
print("Total items:", len(shopping))

print("whatever") 
