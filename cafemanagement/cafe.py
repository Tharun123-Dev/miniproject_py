#cafe management
#1.cafe entry "greeetings
#2.showing menu
#3.note the item
#4.check the item in our menu
  #if yes: add the cost
  #ask user for anything else
#if yes : note the second ite,m
#check the item in our menu
#calculate total cost & display
#if no: end order & display cost
#if no:display the error message

menu={
    "pizza":50,
    "burger":100,
    "pop corn":150,
    "chicken puff":100,
}

print("welcome to our Nani's cafe")
#menu
print('pizza:50\nsalad:30\nburger:100\npop corn:150\nchicken puff:100')
#user item
order_item=input("enter your item: ")
#checking in menu
total=0
if order_item in menu:
    total+= menu[order_item]
    order=input("do you want anything else (yes/No): ")
    if order=="yes":
        order_item2=input("enter your  second item: ")
        if order_item2 in menu:
            total+=menu[order_item2]
            print(f'your order value {total}')
    else:
        print(f'Your order value {total}')

    

else:
    print("you entered a wrong item")



