
import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

mail_host = 'smtp.163.com'
mail_user = 'deyunce@163.com'
mail_key = 'ZQSAYUQWWFUWORIF'
sender_mail = f'{mail_user}'
receivers_mail = [f'{mail_user}']

# 编写带附件的邮件主体（包含正文内容和附件两个部分）
message = MIMEMultipart()
message['Subject'] = '这是一封带有附件的测试邮件'
message['From'] = f'{mail_user}'
message['To'] = f'{mail_user}'

content_text = '本轮测试已结束，具体测试结果请查看附件详情'
body = MIMEText(content_text, 'plain', 'utf-8')
# 把正文内容附加到message邮件主体对象
message.attach(body)  # attach 附加；attachment 附件

# 设置附件的文件路径
log_file_path = './attachment.log'
# ==================== 字节流的知识补充 ==========================
# my_stream = bytes('deyunce', 'utf-8')
# print(type(my_stream))  # <class 'bytes'>
# ==================== end ==========================
# 以二进制+只读模式的方式打开文件（生成 文件 对象）
log_file_content = open(file=log_file_path, mode='rb')
# 读取文件对象的内容，然后实例化 MIMEApplication 类，生成 附件 对象
attachment = MIMEApplication(log_file_content.read())
# 文件对象已经没作用了，关闭并销毁该对象
log_file_content.close()
# 给 附件 对象添加头信息
attachment.add_header('content-disposition', 'attachment', filename='日志文件.log')
# content disposition 内容部署

# 把附件对象附加到message邮件主体对象中
message.attach(attachment)

# 登录邮箱，发送邮件
smtp_obj = smtplib.SMTP()
smtp_obj.connect(mail_host, 25)
smtp_obj.login(mail_user, mail_key)
smtp_obj.sendmail(sender_mail, receivers_mail, message.as_string())
smtp_obj.quit()