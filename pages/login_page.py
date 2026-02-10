
from common.log import DycLogger

logger = DycLogger().get_logger()

def user_login_in_login_page():
    logger.critical('这是一个login日志')


user_login_in_login_page()