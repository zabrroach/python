# Storing values
tree1 =  98
tree2 =  94
tree3 =  41
tree4 =  95
tree5 = 11

#find the total of trees
sum = tree1+tree2+tree3+tree4+tree5
print("the suum of all the 5 trees is: ",sum )

#finding the avrage of trees
avrage = sum/5
print("the avrage of all tree is:",avrage)

#taking total amount as input from user
Amount =int(input("please enter amount from withdraw :"))

#Calculating the number of notes of different denominations
note_1 = Amount//100
note_2= (Amount%100)//50
note_3 = ((Amount%100)%50)//10

print("note of 100 rupee" , note_1)
print("note of 50 rupee" , note_2)
print("note of 10 rupee" , note_3)





