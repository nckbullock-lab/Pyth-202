'''You work for a bakery that sells two items: muffins and cupcakes. The number
of muffins and cupcakes in your shop at a given time is stored in the variables
muffins and cupcakes which you will define, the store as 10 muffins and 10
cupcakes. Write a program that takes strings from standard input indicating what
your customers are buying ("muffin" for a muffin, "cupcake" for a cupcake). If
they buy a muffin, decrease muffins by one, and if they buy a cupcake, decrease
cupcakes by 1. If there is no more of that baked good left, print ("Out of stock
"). Once you are done selling, input "0", and have the program print out the
number of muffins and cupcakes remaining, in the form "muffins:9 cupcakes:3"
(if there were 9 muffins and 3 cupcakes left, for example).'''

# set variables; store supply
muffins = 10
cupcakes = 10

# set loop for purchase of muffin/cupcake
purchase = input('Would you like a cupcake or a muffin? ')

while purchase != "0":
    if purchase == 'muffin' and muffins > 0:
        muffins -= 1
    if purchase == 'muffin' and muffins == 0:
        print('Muffins are out of stock. ')
    if purchase == 'cupcake' and cupcakes > 0:
        cupcakes -= 1
    if purchase == 'cupcake' and cupcakes == 0:
        print('Cupcakes are out of stock. ')
    purchase = input('Would you like a cupcake or a muffin? ')

# print remaining      
print('muffins remaining: ' ,muffins )
print('cupcakes remaining: ' ,cupcakes )
    
