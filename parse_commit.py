import os
import subprocess
import configparser
from datetime import datetime

def get_current_branch():
    """获取当前git分支名，兼容Python3.8"""
    cmd = ["git", "rev-parse", "--abbrev-ref", "HEAD"]
    res = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8"
    )
    if res.returncode == 0:
        return res.stdout.strip()
    return "unknown"

def run_git_command(args):
    """封装git命令执行，3.8通用"""
    proc = subprocess.run(
        args,
        cwd=os.getcwd(),
        capture_output=True,
        text=True,
        encoding="utf-8"
    )
    if proc.returncode != 0:
        return []
    return proc.stdout.strip().splitlines()

def get_all_changed_c_cpp_files():
    """获取所有变更.c/.cpp文件，去重"""
    # 未add的修改
    work_area_lines = run_git_command(["git", "diff", "--name-status", "HEAD"])
    # 已git add暂存的修改
    staged_lines = run_git_command(["git", "diff", "--cached", "--name-status", "HEAD"])

    all_lines = work_area_lines + staged_lines
    allow_suffix = (".c", ".cpp")
    file_list = []

    for line in all_lines:
        line = line.strip()
        if not line:
            continue
        # 分割状态与文件路径
        split_result = line.split(maxsplit=1)
        if len(split_result) != 2:
            continue
        status, file_path = split_result

        # 只保留c/cpp文件
        if file_path.endswith(allow_suffix):
            file_name = os.path.basename(file_path)
            file_list.append({
                "file_path": file_path,
                "file_name": file_name,
                "change_status": status
            })

    # 去重
    unique_list = []
    exist_paths = set()
    for item in file_list:
        if item["file_path"] not in exist_paths:
            exist_paths.add(item["file_path"])
            unique_list.append(item)
    return unique_list

def write_change_to_ini(file_records, ini_file_name="c_cpp_change_record.ini"):
    cfg = configparser.ConfigParser()
    now_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    branch_name = get_current_branch()

    cfg["BaseInfo"] = {
        "record_time": now_time,
        "current_branch": branch_name,
        "filter_suffix": ".c,.cpp",
        "total_file_count": str(len(file_records))
    }

    for index, file_info in enumerate(file_records, start=1):
        section_name = "File{}".format(index)
        cfg[section_name] = {
            "relative_path": file_info["file_path"],
            "file_name": file_info["file_name"],
            "change_type": file_info["change_status"]
        }

    # utf8写入ini，解决Windows中文乱码
    with open(ini_file_name, "w", encoding="utf-8") as f:
        cfg.write(f)
    abs_path = os.path.abspath(ini_file_name)
    print("变更记录已写入ini文件：", abs_path)

if __name__ == "__main__":
    change_files = get_all_changed_c_cpp_files()
    if not change_files:
        print("当前仓库无修改的 .c / .cpp 文件")
    else:
        write_change_to_ini(change_files)
        print("\n本次变更的C/C++文件清单：")
        for item in change_files:
            print("[{}] {}".format(item["change_status"], item["file_path"]))