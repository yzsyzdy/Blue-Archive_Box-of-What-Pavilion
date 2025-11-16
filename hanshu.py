import subprocess
import sys

def runpython(script_path):
    """运行另一个 Python 脚本并等待其结束"""
    try:
        result = subprocess.run([sys.executable, script_path], 
                              capture_output=True, text=True)
        print(f"返回码: {result.returncode}")
        print(f"输出: {result.stdout}")
        if result.stderr:
            print(f"错误: {result.stderr}")
    except Exception as e:
        print(f"运行脚本时出错: {e}")
def cjwj(name,sr):
    with open(name,'w') as file:
        file.write(sr)