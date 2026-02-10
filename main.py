
'''
import logging
loger = logging.getLogger(name='1')
loger.setLevel(logging.DEBUG)

fmt = logging.Formatter('%(name)s - %(asctime)s - %(filename)s:[%(lineno)s] - [%(levelname)s] - %(message)s')

sh = logging.StreamHandler()
sh.setLevel(logging.DEBUG)
sh.setFormatter(fmt)

loger.addHandler(sh)

# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    logging.debug('这是一条debug信息日志')
    logging.info('这是一条info信息日志')
    logging.warning('这是一条warning信息日志')
    logging.error('这是一条derror信息日志')
    logging.critical('这是一条critical信息日志')
'''

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助


import time
from common.send_email import SendEmail

start_time = time.time()

# 模拟用例一共执行了10秒
time.sleep(10)


# 上面的用例全部执行完毕后，调用发邮件模块
end_time = time.time()

mail_host = 'smtp.163.com'
mail_user = 'xxx@163.com'
mail_key = 'xxx'
sender = 'xxx@163.com'
send_email = SendEmail(mail_host, mail_user, mail_key, sender, 'xxx@qq.com', 'xxx@163.com')

case_count = 100
passed_case = 85
failed_case = 15
passed_rate = passed_case / case_count * 100
# execution_time = '%.2f' % (end_time-start_time)
execution_time = f'{end_time-start_time:.2f}'

# 定义报告模板
report_content_template = 'XXX项目自动化测试报告结果：\n' \
                          f'用例执行数量：{case_count}；通过数量：{passed_case}；失败数量：{failed_case}\n' \
                          f'通过率：{passed_rate}%\n' \
                          f'执行总耗时：{execution_time}秒'
send_email.send_email_by_text(report_content_template, subject='XXX项目自动化测试报告 by 余杰')