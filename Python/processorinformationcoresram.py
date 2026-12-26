import platform
import psutil

print("Processor : ",platform.processor)
print("Architecture : ", platform.machine)
print("physical cores :",psutil.cpu_count(logical=False))
print("Logical cores :",psutil.cpu_count(logical=True))

ram  = psutil.virtual_memory()

print("Total ram :",ram.total/(1024 ** 3), "GB")

hdd = psutil.disk_usage("/")

print("Total Disk Size :",hdd.total/(1024 ** 3),"GB")
print("used Disk Size :",hdd.used/(1024 ** 3),"GB")
print("free Disk Size :",hdd.free/(1024 ** 3),"GB")