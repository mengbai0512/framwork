
import time

for_list = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
print(for_list)

# time时间模块（自带）：提供了一些常用的时间相关功能，在Python中经常被使用的一个内置模块
import time
# (1) 获取当前时间的时间元组（struct_time对象）
# current_time = time.localtime()
# print(current_time)
# time.struct_time(tm_year=2025, tm_mon=6, tm_mday=2, tm_hour=10, tm_min=38, tm_sec=51, tm_wday=0, tm_yday=153, tm_isdst=0)

# (2) 返回格式化的时间字符串（往往和localtime连用）
# 常用的格式
# '2025-06-02 10:55:32'
# '%Y-%m-%d %H:%M:%S'
# strftime = str+f+time = stringify+formatted+time => 把一个格式化的时间转换成字符串
# fomattedTime1 = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
# fomattedTime2 = time.strftime('%Y-%m-%d', time.localtime())
# print(fomattedTime1)
# print(fomattedTime2)

# (3) 线程睡眠（停止当前线程的运行，利用这个特点，selenium里面可以做到等待）
# time.sleep(5)  # 等待5秒

# (4) 获取当前时间的时间戳
# current_time = time.time()
# print(current_time)
# 1748832790.6837046

# 时间戳的经典：自动化测试里去统计脚本运行时间
start_time = time.time()
time.sleep(1)
end_time = time.time()
running_time = end_time-start_time
print('脚本运行了：%.2f秒' % running_time)
print(f'脚本运行了：{running_time:.2f}秒')