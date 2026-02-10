
import logging
# (1) 通过getLogger方法实例化logger总台对象
logger = logging.getLogger()
# (2) 给总台设置日志等级（日志等级的值直接使用logging.xx生成）
logger.setLevel(logging.DEBUG)  # 设成DEBUG级别，你分台才有资格设成高等级的（实际作用在分台）
# (3) 设置格式器（其实是Formatter类的实例对象）
fmt = logging.Formatter('%(name)s - %(asctime)s - %(filename)s:[%(lineno)s] - [%(levelname)s] - %(message)s')
# (4) 获取sh流处理器对象（分台）
sh = logging.StreamHandler()
# (5) 给sh流处理器对象设置日志等级
sh.setLevel(logging.ERROR)
# (6) 获取fh文件处理器对象（分台）
# 把日志文件先添加出来
log_file_path = './myLog.log'
import os
if not os.path.exists(log_file_path):
    with open(file='./myLog.log', mode='x', encoding='UTF-8') as f:
        pass
fh = logging.FileHandler(filename='./myLog.log', mode='a', encoding='UTF-8')
# (7) 给fh文件处理器对象设置日志等级
fh.setLevel(logging.DEBUG)
# (8) 分别给sh和fh对象设置格式（传入格式器的实例对象）
sh.setFormatter(fmt)
fh.setFormatter(fmt)

# (7) 在总台添加2个分台处理器（总台绑定分台）
logger.addHandler(sh)
logger.addHandler(fh)

if __name__ == '__main__':
    logging.info('只在文件日志里现实')
    logging.error('在文件日志和流日志里都现实')