
# DQL = data query language = 数据查询语言（select）
# DML = data manipulate language = 数据操作语言（insert | update | delete）
# DDL = data definition language = 数据定义语言（create database | create table | drop table ...）

import pymysql

host_name = '47.103.126.208'
port_num = 3306
user_name = 'deyunce'
pwd = '123456'
db_name = 'studentsDB'

conn = pymysql.connect(host=host_name, port=port_num, user=user_name, password=pwd, database=db_name)
cursor = conn.cursor()

table_name = 'yujie_66'
field_name = 'mobile'
field_old_value = '13212345678'
field_new_value = '18812312388'
sql_update = f'update {table_name} set {field_name} = {field_new_value} where {field_name} = {field_old_value};'
cursor.execute(sql_update)
conn.commit()  # commit刚才执行的sql语句代码

cursor.close()
conn.close()
