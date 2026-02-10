import smtplib

from email.mime.text import MIMEText

# 【邮件配置信息】
# 网易163邮箱的主机域名
mail_host_163 = 'smtp.163.com'
# 登录网易163邮箱的账号名
mail_user_163 = '17886693648@163.com'
# 登录网易163邮箱的密钥
mail_key_163 = 'MUadLZfLbSJQfKKt'

# # 发邮件的邮箱的email地址
sender_163 = '17886693648@163.com'  # 网易163邮箱
# # 邮件接收者的列表
receiver = '17886693648@163.com'  # 收件人的邮箱
cc_mail = '18836315208@163.com'  # Cc抄送收件人的邮箱
bcc_mail = '18836315208@163.com'  # Bcc密送收件人的邮箱
receivers = [receiver] + [cc_mail] + [bcc_mail]
# # 【定义邮件正文】
# # 邮件的主体内容（普通文本）
content_plain = '小黑子漏出鸡脚了\n' \
                '普通文本信息'
#
# # 【创建邮件内容】
# # 普通文本：plain
message = MIMEText(content_plain, 'plain', 'utf-8')
# # 邮件主题
# message['Subject'] = '这是一封德云测发给你的测试邮件'
# # 发件人（邮件显示效果）
message['From'] = 'xudayee@163.com'  # 网易163邮箱
# # 收件人（邮件显示效果）
# # 多个邮件写在一个字符串内，以分号或逗号相隔
message['To'] = f'{receiver}'
message['Cc'] = f'{cc_mail}'
message['Bcc'] = f'{bcc_mail}'


# 【发送邮件】
# (1) 实例化SMTP类
smtp_obj = smtplib.SMTP()  # 计算机设备名不可以是中文，不然会报错（有些计算机是没事儿的）
# smtp_obj = smtplib.SMTP(local_hostname="deyunce")  # 临时解决方案：传入local_hostname参数即可
# (2) 连接邮箱，SMTP端口号一般为25
smtp_obj.connect(mail_host_163, 25)  # 网易163邮箱
# (3) 登录邮箱
smtp_obj.login(mail_user_163, mail_key_163)  # 网易163邮箱
# (4) 发送邮件
# 参数1：发邮件的邮箱的email地址
# 参数2：邮件接收者的列表
# 参数3：所创建的邮件内容
smtp_obj.sendmail(sender_163, receivers, message.as_string())  # 网易163邮箱
# (5) 退出邮箱（关闭邮箱连接、销毁邮箱的实例对象）
smtp_obj.quit()