# 文件操作
## 1. 文件的读取操作
### 1. 打开文件：`open(name, mode, encoding)`
会返回一个文件对象
- name：相对路径/绝对路径
- mode：打开文件的模式
- encoding：编码格式(UTF-8)

**mode常用的三种基础访问模式**：
模式 | 描述
---|---
r | 只读。文件的指针在文件的开头
w | 打开一个文件用于写入。若原先有内容则清空，若文件不存在则创建
a | 追加写入，写在已有内容之后。若文件不存在则创建

### 2.读取文件
- `file.read(num)`：从文件中读取num字节长度的数据（无参数则读取文件中所有数据）
- `readlines()`：按照行的方式把整个文件中的内容进行一次性读取，以列表的形式返回
- `readline()`：一次读取一行内容

### 3.关闭文件：`close()`

### 4. `with open`语法
````python
with open("python.txt", "r", encoding='UTF-8') as f:
    f.readlines()
````

## 2. 文件的写入操作
````python
# 1.打开文件
f = open('python.txt', 'w')
# 2.文件写入
f.write('hello, world')
# 3.内容刷新
f.flush()
````