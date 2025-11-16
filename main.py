import sys
import os
import hanshu

from PyQt5 import QtWidgets

# 导入转换后的 UI 文件
from BA_stzx import Ui_MainWindow

class MainApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        
        # 创建 UI 实例并设置
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        self.showMaximized()#窗口最大化
        
        # 初始化连接
        self.setup_connections()
        
        # 自定义初始化
        self.custom_init()
    
    def setup_connections(self):
        #连接信号和槽     
        self.ui.DesktopButton.clicked.connect(self.on_button_clicked)
        self.ui.UserButton.clicked.connect(self.User_clicked)
        self.ui.NetButton.clicked.connect(self.Net_clicked)
        self.ui.SetButton.clicked.connect(self.Set_clicked)
        self.ui.GameButton.clicked.connect(self.Game_clicked)
            
    def custom_init(self):
        """自定义初始化"""
        self.setWindowTitle("什亭之匣")
        self.ui.stackedWidget.setCurrentIndex(0)
        # 其他初始化代码...
    def on_button_clicked(self):#点击按钮切换页面
        self.ui.stackedWidget.setCurrentIndex(0)
    def User_clicked(self):
        self.ui.stackedWidget.setCurrentIndex(1)
    def Set_clicked(self):
        self.ui.stackedWidget.setCurrentIndex(2)
    def Game_clicked(self):
        self.ui.stackedWidget.setCurrentIndex(3)
    def Net_clicked(self):
        hanshu.runpython("web.py")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    
    # 创建并显示窗口
    window = MainApp()
    window.show()
    
    sys.exit(app.exec_())