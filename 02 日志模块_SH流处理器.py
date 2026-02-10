
# (1) logging库是一个日志总台的概念，下面有2个分台日志处理器：
# SH = StreamHandler 流处理器
# FH = FileHander 文件处理器
# (2) 日志的等级，从低到高：debug -> info -> warning -> error -> critical
# debug 代码调试级日志信息（开发人员本地开发环境会切成这个，最细的）
# info 软件运行时普通日志信息（软件运行时的默认等级，99%）
# warning 警告级日志信息
# error 异常错误级日志信息
# critical 严重错误级日志信息
# 日志只会记录当前所设置的等级及以上等级的信息
# (3) 总台的等级建议设置成debug最低级别，那么分台的等级可以设成高一点
# SH(Pycharm运行结果里)设成debug/warning/error级别（开发环境用）
# FH(日志写到文件里)设置成info级（生产环境用）

import logging
# (1) 通过getLogger方法实例化logger总台对象
logger = logging.getLogger(name='deyunce')
# (2) 给总台设置日志等级（日志等级的值直接使用logging.xx生成）
# logging.DEBUG
# logging.INFO
# logging.WARNING
# logging.ERROR
# logging.CRITICAL
logger.setLevel(logging.DEBUG)  # 设成DEBUG级别，你分台才有资格设成高等级的（实际作用在分台）

# (3) 设置格式器（其实是Formatter类的实例对象）
fmt = logging.Formatter('%(name)s - %(asctime)s - %(filename)s:[%(lineno)s] - [%(levelname)s] - %(message)s')
# %(name)s：日志记录器（logger对象）名称，如果入参，则名称显示为入参的值，如果不入参，则名称显示为root
# %(asctime)s：当前时间的可读格式，例如“2023-08-13 10:27:42,103”
# %(filename)s：被执行的文件名称
# %(lineno)s：日志记录语句所在的代码行
# %(levelname)s：日志消息的级别：DEBUG, INFO, WARNING, ERROR或CRITICAL
# %(message)s：日志消息的内容
# 以上，可以根据实际情况，进行增删，也可以进行顺序的调整

# (4) 获取sh流媒体对象（分台）
sh = logging.StreamHandler()
# (5) 给sh流媒体对象设置日志等级
sh.setLevel(logging.DEBUG)
# (6) 给sh流媒体对象设置格式（传入格式器的实例对象）
sh.setFormatter(fmt)

# (7) 在总台添加分台处理器（总台绑定分台）
logger.addHandler(sh)


if __name__ == '__main__':
    # 使用logger日志对象，点出各种日志等级的方法，传入日志消息
    logger.debug('这是一条debug信息日志')
    logger.info('这是一条info信息日志')
    # '%(name)s - %(asctime)s - %(filename)s:[%(lineno)s] - [%(levelname)s] - %(message)s'
    logger.warning('这是一条warning信息日志')
    logger.error('这是一条error信息日志')
    logger.critical('这是一条critical信息日志')
