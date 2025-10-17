thepalindrome=input("enter a name:")
for i in range(len(thepalindrome)//2):
     if thepalindrome[i] !=thepalindrome[len(thepalindrome)-1-i]:
          print("its not a palindrome")
          break
else:
     print("its a palindrome")     