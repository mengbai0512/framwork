
import pymysql


class MySQLDB:
    def __init__(self, host, port, user, password, database):
        self.conn = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database
        )
        self.cursor = self.conn.cursor()

    def execute_sql(self, sql):
        self.cursor.execute(sql)
        self.conn.commit()

    def query_and_fetch(self, sql, fetch_mode='one', many_size=0):
        self.execute_sql(sql)
        if fetch_mode.upper() == 'ONE':
            return self.cursor.fetchone()
        elif fetch_mode.upper() == 'MANY':
            return self.cursor.fetchmany(many_size)
        elif fetch_mode.upper() == 'ALL':
            return self.cursor.fetchall()
        else:
            return self.cursor.fetchall()

    def __del__(self):
        self.cursor.close()
        self.conn.close()


if __name__ == '__main__':
    my_sql_db = MySQLDB(
        host='47.103.126.208',
        port=3306,
        user='deyunce',
        password='123456',
        database='studyDB'
    )
    query_sql = 'select * from t_banji;'
    data = my_sql_db.query_and_fetch(query_sql, 'many', 2)
    print(data)