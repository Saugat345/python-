#print("suyog pokharel")# print("suyog pokharel")
# #variable=container which can save data
# #data types=float,int,boolean,string
# x=10
# # print(10.65)
# # print(True)
# # print("suyog pokharel")
# print(type(x))
# name="suyog pokharel"
# age=20
# address="dolakha"
# is_graduate=False
# print(name,type(name))
# print(age,type(age))
# print(address,type(address))
# print(is_graduate,type(is_graduate))
# Four sample lists
list1 = [10, 20, 30]
list2 = [5, 15, 10]
list3 = [25, 25]
list4 = [1, 2, 3, 4]

# Store lists in another list for easy access
lists = [list1, list2, list3, list4]

# Initialize variables to find minimum sum
min_sum = float('inf')
min_list = []
min_avg = 0

# Four lists
list1 = [10, 20, 30]
list2 = [5, 15, 10]
list3 = [25, 25]
list4 = [1, 2, 3, 4]

# Put all lists in one main list
all_lists = [list1, list2, list3, list4]

# Set initial values
min_sum = sum(all_lists[0])
min_list = all_lists[0]
min_avg = min_sum / len(all_lists[0])

# Loop through each list
for lst in all_lists:
    total = sum(lst)
    avg = total / len(lst)
    print("List:", lst, "Sum:", total, "Average:", avg)

    if total < min_sum:
        min_sum = total
        min_list = lst
        min_avg = avg

# Print list with minimum sum
print("\nList with Minimum Sum:", min_list)
print("Minimum Sum:", min_sum)
print("Average of Minimum Sum List:", min_avg)

