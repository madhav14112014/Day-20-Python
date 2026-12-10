#Creating two fruit baskets as sets.
basket_1 = {"apple", "banana", "orange", "mango", "apple"}
basket_2 = {"grapes", "pineapple", "kiwi", "guava", "papaya", "kiwi"}
print("Basket 1:", basket_1)
print("Basket 2:", basket_2)

#Adding a new fruit to basket 2.
basket_2.add("banana")
print("Basket 2 after adding banana:", basket_2)
#Finding common fruit in both the baskets.
common_fruits = basket_1.intersection(basket_2)
print("Common fruits in both baskets:", common_fruits)
#Finding overall fruits in both the baskets.
all_fruits = basket_1.union(basket_2)
print("All fruits in both baskets:", all_fruits)

#Creating an array of frui counts using an array module.
import array as arr
fruit_counts = arr.array('i', [5, 3, 2, 7, 2, 4])
print("Fruit counts array:", fruit_counts)

#Adding new fruit counts to the array.
fruit_counts.insert(0,2)
fruit_counts.append(6)
print("Fruit counts array after adding new counts:", fruit_counts)

count_of_two = fruit_counts.count(2)
print("number of times 2 appears in the fruit counts array:", count_of_two)

fruit_counts.reverse()
print("Reverse fruit counts array:", fruit_counts)

print("=======Class Fruit Basket Organiser=======")
print("Basket 1:", basket_1)
print("Basket 2:", basket_2)
print("Shared fruits in both baskets:", common_fruits)
print("All fruits in both baskets:", all_fruits)
print("Fruit counts array:", fruit_counts)