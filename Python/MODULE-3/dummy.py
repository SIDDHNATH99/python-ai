# def foo(*args, **kwargs):
#     print(args)
#     print(kwargs)

# foo(1,2,3, False, name='sid', age=18)

# # positional or keyword only parameters
# def func_name(a, /, *, b):
#     print(a,b)

# func_name(10, b='sid')

#for int
def change_int(x):
    x = 30
    print("inside" , x)

a = 20 
change_int(a)

print("outside" , a)

#for list
def change_list(x):
    x.append(30)
    print("inside" , x)

b = [10,20] 
change_list(a)

print("outside" , a)