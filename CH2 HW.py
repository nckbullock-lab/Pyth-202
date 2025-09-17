'''Assume each pizza has 8 slices. Assume that there is a family of 4: Father,
Mother, Brother, sister. Ask how many slices each person in the family eats.
Then calculate how many whole pizzas you need to order and how many pizza slices
are leftover after everyone is done eating. So if everyone is eating 3 slices
you need 2 pizzas with 4 leftover slices.'''

# Constant = 8 slices/pizza
# Ask how many slices each family member would like.
# Variables:leftover, pizza, father, mother, brother, and sister
pizza = 8
father = int(input('Father, how many slices do you eat? '))
mother = int(input('Mother, how many slices do you eat? '))
brother = int(input('Brother, how many slices do you eat? '))
sister = int(input('Sister, how many slices do you eat? '))

# Calculate how many slices are being consumed.
total_slices = father + mother + brother + sister

#Calculate how many pizzas you need to order, there must be a min of 1 pizza
order = pizza + (total_slices // pizza) - pizza

#Calculate leftover %
leftover = total_slices % pizza


#print results
print('Order: ', order ,'pizzas')
print('Leftover: ', leftover ,'slices')

