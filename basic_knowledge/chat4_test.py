op_str = "itheima itcast boxuegu"

it_num = op_str.count("it")
print(f"There are {it_num} in the string {op_str}")

str2 = op_str.replace(" ", "|")
print(f"After the string {op_str} is replaced, the new string is {str2}")

str_list = str2.split("|")
print(f"Split the string {op_str} with |, we get the list: {str_list}")

op_str = "万过薪月, 员序程马黑来, nohtyP学"
str3 = op_str[::-1]
str4 = str3[str3.index("黑") : str3.index("员") + 1  : 1]
print(str4)

list1 = ['黑马程序员', '传智播客', '黑马程序员', '传智播客', 'itheima', 'itcast', 'itheima', 'itcast', 'best']
set1 = set()
for i in list1:
    set1.add(i)
print(set1)

dict1 = {
    "王力宏" : {
        "部门" : "科技部", 
        "工资" : 3000, 
        "级别" : 1
    }, 
    "周杰伦" : {
        "部门" : "市场部",
        "工资" : 5000,
        "级别" : 2
    },
    "林俊杰" : {
        "部门" : "市场部", 
        "工资" : 7000,
        "级别" : 3
    },
    "张学友" : {
        "部门" : "科技部",
        "工资" : 4000,
        "级别" : 1
    },
    "刘德华" : {
        "部门" : "市场部",
        "工资" : 6000,
        "级别" : 2
    }
}
print(f"全体员工当前信息如下：\n{dict1}")
for i in dict1:
    if dict1[i]["级别"] == 1:
        dict1[i]["级别"] += 1
        dict1[i]["工资"] += 1000
        
print(f"操作后：\n{dict1}")