makeprice=int(input("How much did your product cost to make?"))
sellingpr=int(input("How much do you sell it at?"))
if sellingpr>makeprice:
 print("Let's find your profit")
 print("Profit =")
 pt=sellingpr-makeprice
 print(pt)
 print("Good job! You'r on your way to becoming a \nfully fledged businessman")
else:
 print("You're profit is nothing! You have a loss...")
 negative=makeprice-sellingpr
 print("You have a loss of", negative)
 print("Maybe make another product!")