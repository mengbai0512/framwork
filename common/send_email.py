
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

"""
定义一个类 SendEmail 的类，类中封装两个方法
方法一：实现纯文本邮件的发送
方法二：实现文本+附件的发送
"""


class SendEmail:
    def __init__(self, mail_host, mail_user, mail_key, sender, *receivers):
        # 设置服务器信息
        self.mail_host = mail_host
        self.mail_user = mail_user
        self.mail_key = mail_key
        self.sender = sender
        # 把receivers可变参数这个元组转化成列表
        self.receivers = list(receivers)

    def send_email_by_text(self, content, subject='自动化测试报告邮件_纯文本'):
        # 编写纯文本的邮件主体
        message = MIMEText(content, 'plain', 'utf-8')
        message['Subject'] = subject
        message['From'] = self.sender
        # 如果 receivers 是列表，转化成字符型
        message['To'] = self.__to_receivers_convert(self.receivers)
        # 调用私有方法 __login_and_send 进行邮件的连接、登录和最终发送
        self.__login_and_send(message)

    def send_email_by_att(self, content, attachment_file_path, subject='自动化测试报告邮件_含附件'):
        # 编写含附件的邮件主体
        message = MIMEMultipart()
        message['Subject'] = subject
        message['From'] = self.sender
        # 如果 receivers 是列表，转化成字符型
        message['To'] = self.__to_receivers_convert(self.receivers)
        text_body = MIMEText(content, 'plain', 'utf-8')
        message.attach(text_body)

        att_file = open(file=attachment_file_path, mode='rb')
        att = MIMEApplication(att_file.read())
        att_file.close()
        # 动态获取并定义“附件名称” filename
        file_name = os.path.split(os.path.abspath(attachment_file_path))[1]
        att.add_header('content-disposition', 'attachment', filename=file_name)
        message.attach(att)
        # 调用私有方法 __login_and_send 进行邮件的连接、登录和最终发送
        self.__login_and_send(message)

    def __login_and_send(self, message):
        # 登录并进行发送
        smtp_obj = smtplib.SMTP()
        smtp_obj.connect(self.mail_host, 25)
        smtp_obj.login(self.mail_user, self.mail_key)
        smtp_obj.sendmail(self.sender, self.receivers, message.as_string())
        smtp_obj.quit()

    # 由于邮件主体的 message['To'] 必须是一个字符型，
    # 所以写了一个私有方法，把to_receivers列表转化成字符型，
    # 例如：['212703530@qq.com', 'deyunce@163.com'] -> '212703530@qq.com; deyunce@163.com; '
    def __to_receivers_convert(self, to_receivers):
        if isinstance(to_receivers, list):
            receivers_str = ''
            for receiver in to_receivers:
                receivers_str = receivers_str + receiver + '; '
            return receivers_str
        else:
            print('to_receivers参数的值必须是列表')  # 也可以写入日志


if __name__ == '__main__':
    mail_host = 'smtp.163.com'
    mail_user = 'xxx@163.com'
    mail_key = 'xxx'
    sender = 'xxx@163.com'
    send_email = SendEmail(mail_host, mail_user, mail_key, sender, 'xxx@qq.com', 'xxx@163.com')
    send_email.send_email_by_text('这是一封纯文本的邮件')
    send_email.send_email_by_att('这是一封含附件的邮件', r'./attachment.log')