
# 数据库地址：47.103.126.208
# 端口：3306
# 用户名：deyunce
# 密码：123456
# 唯一的可以写的权限的库是：studentsDB

# -- 创建表
# create table yujie_66
# (
# 	id int primary key,
# 	`name` varchar(100) not null,
# 	mobile char(11) unique not null
# );
# -- 查询表
# select * from yujie_66;
# -- 插入一条数据
# insert into yujie_66(id, `name`, mobile) values (1, '余杰', '13112345678');
# insert into yujie_66(id, `name`, mobile) values (2, '余杰2', '13212345678');
# insert into yujie_66(id, `name`, mobile) values (3, '余杰3', '13312345678');
# -- 修改数据
# update yujie_66 set `name` = '德云测' where mobile = '13112345678';
# -- 删除数据
# delete from yujie_66 where mobile = '13112345678';

# 这个不是自带的，需要pip install pymysql

import pymysql
# 1、连接数据库
# 【数据库信息】
host_name = '47.103.126.208'
port_num = 3306
user_name = 'deyunce'
pwd = '123456'
db_name = 'studentsDB'
# 连接mysql数据池(海豚)，然后进入指定的数据库，获取连接对象
# 连接池对象只做三个事：
# conn.cursor()  # 获取游标对象，进行接下来的操作
# conn.commit()  # 执行commit提交动作（新增一条数据、修改数据、删除）
# conn.close()  # 关闭连接池对象
conn = pymysql.connect(host=host_name, port=port_num, user=user_name, password=pwd, database=db_name)
# 通过连接池对象，获取游标对象（接下来操作的都是游标对象）
cursor = conn.cursor()

table_name = 'yujie_66'
sql_statement = f'select * from {table_name};'
cursor.execute(sql_statement)  # 执行sql语句的唯一方法
# 执行完这句话后，cursor游标对象就存储了查询结果表的全部行和列
# fetch 拿、取得、提取[计]
# (1) fetchone 查看当前游标所在的单行数据（包含投影select的列），读取完当前行后，游标自然进入下一行，下一次用同样的方法，获取下一行数据
# line1 = cursor.fetchone()
# print(line1, line1[0], line1[1], line1[2])
# line2 = cursor.fetchone()
# print(line2)

# (2) fetchall 获取所有行（外层元组），内层的所有元组元素就是一行行的数据
all_lines = cursor.fetchall()
print(all_lines)
# 实战：查看手机是否存在
# field_name = 'mobile'
# sql_statement = f'select {field_name} from {table_name};'
# cursor.execute(sql_statement)  # 执行sql语句的唯一方法
# all_lines = cursor.fetchall()
# flag = False  # flag 标志、旗帜
# for line in all_lines:
#     if line[0] == '13212345678':
#         print('有这个手机号')
#         flag = True
# if not flag:
#     print('该手机号不存在')

# (3) fetchmany(size) 获取当前游标开始的size行（外层元组），内层的所有元组元素就是一行行的数据，如果是0，就等于1（size是自然数）
field_name = 'mobile'
sql_statement = f'select `name`, {field_name} from {table_name};'
cursor.execute(sql_statement)  # 执行sql语句的唯一方法

two_lines = cursor.fetchmany(2)
print(two_lines)

cursor.close()
conn.close()