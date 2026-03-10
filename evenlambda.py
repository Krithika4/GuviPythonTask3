num_list=[1,2,3,4,5,6,7,8,9,10]
is_even=lambda x:x%2==0
squares=[x**2 for x in num_list if is_even(x)]
print(squares)