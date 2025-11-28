#create a def called get_array which receive an array as argument
#check that the array is empty to show error massage
#create a var to save the last index of array
#deleting last index with pop method
#inserting last index in array 
#printing final array

def get_array(arr):
    if len(arr)==0:
        print("your array is empty")
    else:    
        lastindex=arr[len(arr)-1]
        arr.pop()
        arr.insert(0,lastindex)
        print(arr)
        
print(get_array([]) )    

#get_array receive array
#if check that array is empty to show error masage otherwise it create a var to save last index before deleting
#with pop method we delete the last index from array 
#then we add the last index to array in first place with insert method
#print the final arr



#create a function called remove_negative that receive an array as an argument
#checking if the array is empty and print a massage
#creating an empty array to save changes
#loop through array to check which one is bigger than 0
#appending those have the condition to empty array
#return the result
def remove_negative(array):
    if len(array)==0 :
       print("you should enter numbers")
    else:   
       result=[] 
       for x in array:
          if(x>=0):
             result.append(x)
       return(result)
      
print(remove_negative([1,-2,4,1]))  


#remove_negative receive an array
#if check that the array received by def is empty or not
#if its empty it shows the massage :you should enter numbers and if it was not empty the array goes to loop
#for loop check every index if they are bigger than 0 which means its posetive or zero they can append to empty array we created
#return shows the final array which includs only possitive numbers and zero




#create def called longest_word which receive a string as an argument
#convert string to array with split method 
#create a var called longest to compare with each index
#loop through each index to compare them with longest
#return the longest

def longest_word(str):
    arr=str.split()
    longest=""
    for x in arr :
        if len(x)>len(longest):
            longest=x
    return longest
        
    
    
print(longest_word("hi i am eli with python in challenge haha"))  


#def longest_word recive string as an argument
#split methode convert string to array
#create a empty var to compare
#for loop get each index and with if it check that length of each index is longer than other or not.first index compare with empty var so longest will be "hi" then next index come in for loop to compare so hi will compare with "i" bcz length of i is less than hi so hi will remain in longest and thus continue till last index 
#return the longest word





#create a def called max_of_each which receive 4sub arrays as argument
#check that def receive 4 sub array  otherwise it print a massage :you need to enter 4 sub array
#create an empty array to save max index of each sub array
#loop through each array to find the max number
#append max number to emty array
#return the result

def max_of_each (array):
    if len(array) != 4:
        print("you need to enter exactly 4 sub array")
    else:
        result=[]
        for x in array:
            largest=max(x)
            result.append(largest)
    return result    
          
        
        
print(max_of_each([[13, 27, 18, 26], [32, 35, 37, 39], [1000, 1001, 857, 1],[1,2,3]]))        
        
#the array received be def max_of_each 
#if check that it has 4 index other wise it shows the error massage
#if it has 4 index an empty array is created
#for loop check every sub array and return the max of each sub array
#max number of each sub array saved in a variable named laegest
#append the max number to empty array 
#return max number of each sub array in one array

#create a def called titleCase which receive array as an argument
#loop through array to get each index of array and capitalize the first letter
#printing each index after capitalize


def titleCase(array):
    for i in array :
        x=i.capitalize()
        print (x, end=' ')
        
titleCase(["hello","i","am","eli"])     

#def titleCase receive array
#for loop go through each index
#with capitalize method the first letter of each index become uppercase
#print each index next to each other with using end