import configparser
import os

# https://www.codeleading.com/article/81925301711/
# https://qiushao.net/2020/03/15/c++/c++%E7%BC%96%E7%A0%81%E8%A7%84%E8%8C%83%E6%A3%80%E6%9F%A5/index.html

def get_file(root_path, all_files):   
    files = os.listdir(root_path)    
    for file in files:
        if not os.path.isdir(root_path + '/' + file):   # not a dir
            all_files.append(root_path + '/' + file)            
        else:  # is a dir
            get_file((root_path+'/'+file),all_files)        
    return all_files

cf = configparser.ConfigParser()
cf.read("src_path.ini")  # 读取配置文件，如果写文件的绝对路径，就可以不用os模块
for item in cf.options('srcpath'):    
    rootdir = cf.get('srcpath', item)
    list = os.listdir(rootdir) #列出文件夹下所有的目录与文件    
    print("len(list)", len(list),rootdir)
    paths = get_file(rootdir,[]);
    for path in paths:
        str = "python cpplint.py %(path)s --counting=toplevel --output=vs7 >> %(item)s 2>&1"%{'path':path, 'item':item}       
        print("==========path==========", path)
        os.system(str)
print("------end--------")
