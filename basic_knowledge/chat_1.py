# 字面量——写在代码中的固定的值
"lyh"
print("lyh")

# 注释

# 数据类型
print(type(123))
print(type(1.1))
print(type("lyh"))

#类型转换
print(int(1.1))
print(float(1))
print(str(1.1))
print(type(str(1.1)))

#运算符
print(7/4)
print(7//4)
print(7%4)
print(2*3)
print(2**3)

#字符串拼接
str1 = "lyh"
str2 = "666"
print(str1 + str2)

#字符串的格式化
num = 12345
print("my number is %d" % num)

# 数字精度控制
# m.n m控制宽度，设置宽度不小于数字自身
# .n控制小数点进度，对小数四舍五入
num1 = 11
num2 = 11.345
print("数字11宽度限制5, 结果是: %5d" % num1)
print("数字11宽度限制1, 结果是: %1d" % num1)
print("数字11.345宽度限制7, 小数精度是2, 结果是: %7.2f" % num2)
print("数字11.345宽度无限制, 小数精度是2, 结果是: %.2f" % num2)

# 字符串格式化方法二
name = "lyh"
year = 2005
month = 9
print(f"I am {name}. I was born in {month} in {year} year.")

# input语句 接收后默认字符串类型
print("请告诉我你是谁？")
name = input()
print("you are %s" % name)