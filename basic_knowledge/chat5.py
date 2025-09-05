# 多个返回值

def func1():
    return 1, 2, "lyh"

a, b, c = func1()
print(a ,b, c)

# 关键字参数

def func2(name, age, gender):
    print(f"your name is {name}. your age is {age}. your gender is {gender}.")
    
func2("lyh", 19, "male")
func2(age=3, gender="female", name="qkr")
func2(name=4, age="qkr", gender="animal")

# 缺省参数
def func3(name, age, gender='male'):
    print(f"your name is {name}. your age is {age}. your gender is {gender}.")

func3("lyh", 19)
func3("qkr", 3, "female")

# 不定长参数
def user_info(*args):
    print(args)
    
user_info("lyh")
user_info("qkr", 3, "female")

# 关键字传递
def user_info2(**kwargs):
    print(kwargs)
    
user_info2(name='lyh', age=19, gender='male')
user_info2(name='qkr', age=3, gender='female')

# 函数作为参数传递
def test_func(a):
    result = a(1, 2)
    print(result)
    
def computer(x, y):
    return x + y

test_func(computer)

# lambda匿名函数
def test_func1(a):
    result = a(5, 3)
    print(result)
    
test_func1(lambda x, y: x - y)