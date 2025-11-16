import sys
from PyQt5.QtCore import QUrl
from PyQt5.QtWidgets import QApplication, QMainWindow, QToolBar, QLineEdit, QAction
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtGui import QIcon
zhuye="https://cn.bing.com"#用于编辑浏览器的默认主页
class Browser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        # 创建 QWebEngineView 实例
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl(zhuye))
        
        # 设置浏览器为中央部件
        self.setCentralWidget(self.browser)
        
        # 创建导航工具栏
        navbar = QToolBar()
        self.addToolBar(navbar)
        
        # 后退按钮
        back_btn = QAction('返回', self)
        back_btn.triggered.connect(self.browser.back)
        navbar.addAction(back_btn)
        
        # 前进按钮
        forward_btn = QAction('前进', self)
        forward_btn.triggered.connect(self.browser.forward)
        navbar.addAction(forward_btn)
        
        # 刷新按钮
        reload_btn = QAction('刷新', self)
        reload_btn.triggered.connect(self.browser.reload)
        navbar.addAction(reload_btn)
        
        # 主页按钮
        home_btn = QAction('主页', self)
        home_btn.triggered.connect(self.navigate_home)
        navbar.addAction(home_btn)
        
        # 地址栏
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        navbar.addWidget(self.url_bar)
        
        # 当 URL 改变时更新地址栏
        self.browser.urlChanged.connect(self.update_url)
        
        # 设置窗口属性
        self.setWindowTitle("网页浏览器")
        self.setGeometry(100, 100, 1200, 800)
        
    def navigate_home(self):
        self.browser.setUrl(QUrl(zhuye))
        
    def navigate_to_url(self):
        url = self.url_bar.text()
        # 确保 URL 有协议前缀
        if not url.startswith('http'):
            url = 'https://' + url
        self.browser.setUrl(QUrl(url))
        
    def update_url(self, q):
        self.url_bar.setText(q.toString())

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Browser()
    window.show()
    sys.exit(app.exec_())