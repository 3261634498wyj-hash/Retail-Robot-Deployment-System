import os

#数据的路径，同constants.py里的DATA_DIR
root_dir = "/media/ai/TSD302/market"
#数据集的名称（包括采集的，处理的，训练的）
dataset_name = "get_leshi_green"
#采集的数据集目录
dataset_dir = root_dir + "/" + dataset_name + "/collect_data/"
"""
datasets/
├── dataset_package_test/
│   ├── collect_data/
│       ├── 20240507161455/
│    
└── dataset_package_test_2/
"""

#获取所有子目录/文件名列表
all_data_dir = os.listdir(dataset_dir)
all_data_dir.sort(key=lambda x: int(x))
print(all_data_dir)

idx = 0
for i in all_data_dir:
    print("dealing with: ", i)
    # 拼接Python脚本执行命令:
    #python script_collect2train.py --root_dir /home/dobot/projects/datasets/ --dataset_name dataset_package_test --date_collect 20241010 --idx 0
    CMD = [
        'python', "script_collect2train.py",
        '--root_dir', str(root_dir),
        '--dataset_name', str(dataset_name),
        '--date_collect', i,
        '--idx', str(idx)
    ]
    rt_code = os.system(" ".join(CMD))
    if rt_code:
        break
    idx+=1