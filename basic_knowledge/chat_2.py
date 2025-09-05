# if判断语句
age = input("请输入年龄: ")
age = int(age)
if age >= 18:
    print("我已经成年了。")
elif age < 0:
    print("年龄不存在")
else:
    print("儿童票")
    
# while 循环语句
flag = True
while flag :
    print(flag)
    flag = False

# for 循环语句
name = "lyh"
for x in name :
    print(x)
    
# range 语句
for i in range(5): # range(5) = 0 1 2 3 4
    print(i)
    
for i in range(0, 5): # range(5) = 0 1 2 3 4
    print(i)
    
for i in range(0, 10, 2): # range(0, 10, 2) = 0, 2, 4, 6, 8
    print(i)