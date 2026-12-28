# The random module is needed to generate the list
import random

def generate_random_list():
    aux_list = []
    random_length = random.randint(1, 100)

    for i in range(random_length):
        aux_list.append(random.randint(1, 100))
    return aux_list

my_stupid_list = generate_random_list()

# Write your code below this comment, good luck!

the_last_one = my_stupid_list[-1]
print(the_last_one)
