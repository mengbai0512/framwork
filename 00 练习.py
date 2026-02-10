
import logging
loger = logging.getLogger()
loger.setLevel(logging.DEBUG)

fmt = logging.Formatter('%(name)s - %(asctime)s - %(filename)s:[%(lineno)s] - [%(levelname)s] - %(message)s')

sh = logging.StreamHandler()
sh.setLevel(logging.DEBUG)
sh.setFormatter(fmt)

loger.addHandler(sh)

if __name__ == '__main__':
    logging.debug('这是一条debug信息日志')
    logging.info('这是一条info信息日志')
    logging.warning('这是一条warning信息日志')
    logging.error('这是一条derror信息日志')
    logging.critical('这是一条critical信息日志')

