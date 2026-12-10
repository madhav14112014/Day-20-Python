basket_1 = {"tennis ball", "football", "baseball", "football"}
basket_2 = {"basketball", "rugby ball", "cricketball", "basketball"}
print("Basket 1:", basket_1)
print("Basket 2:", basket_2)
print("=========================================")

basket_2.add("tennis ball")
print("Basket 2 after adding tennis ball:", basket_2)
print("=========================================")

common_balls = basket_1.intersection(basket_2)
print("Common balls in both baskets:", common_balls)
overall_balls = basket_1.union(basket_2)
print("All balls in both baskets:", overall_balls)
print("=========================================")

import array as arr
ball_counts = arr.array('i', [10, 5, 4, 3, 8])
ball_counts.insert(0,4)
ball_counts.append(6)
print("Ball counts array after adding new counts:", ball_counts)

count_of_four = ball_counts.count(4)
print("number of times 4 appears in the ball counts array:", count_of_four)

ball_counts.reverse()
print("Reverse ball counts array:", ball_counts)
print("=========================================")

print("=======Class Ball Basket Organiser=======")
print("Basket 1:", basket_1)
print("Basket 2:", basket_2)
print("Shared balls in both baskets:", common_balls)
print("All balls in both baskets:", overall_balls)
print("Ball counts array:", ball_counts)
print("=========================================")