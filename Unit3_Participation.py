"""
Program Name: Unit_17_Lab

Author: Zachary Ostheimer

Purpose: Random king  name  genorator

Starter Code: None

Date: 03-15-2026

"""

import random
 
 
king_names = [
    "Arthur", "Edmund", "Richard", "Edward", "Henry",
    "Leo", "Aldric", "Magnus", "Godfrey", "Roland",
    "Alex", "Conrad", "Reginald", "James", "Herold"
]
#list of royal first names
 
royal_titles = [
    "the Bold", "the Wise", "the Just", "the Great",
    "the Mighty", "the Conqueror", "the Cruel",
    "the Merciful", "the Magnificent"
]
#list of royal adjective titles
 
chosen_names = random.sample(king_names, 5)
#pick 5 unique names from the list
chosen_titles = random.sample(royal_titles, 5)
#pick 5 unique titles from the list
 
print("--- Your Royal Names ---")
print()
 
for i in range(5):
    print(f"{chosen_names[i]} {chosen_titles[i]}")
    #print name and title together in the format name the adjective