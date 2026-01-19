import sys
import webbrowser
from PyQt5 import uic
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow,QLineEdit
from PyQt5.QtWidgets import QMessageBox,QWidget,QCheckBox,QAction
from PyQt5 import QtCore
from logwidget import Ui_LogWidget  #Ui_LogWidget这个名字需要与logwidget.py中的类名一致
from PyQt5.QtGui import QIcon
from tiaozhuan import Ui_Form
from xiugai import Ui_xiugai


global_user_info = {
    "admin": "同学",
    "password": "000"
}
class login_window(QMainWindow, Ui_LogWidget):
    def __init__(self):
        super(login_window, self).__init__()
        self.setupUi(self)
        self.init()

    def init(self):
        self.btn_log.clicked.connect(self.login_button)
        self.btn_clear.clicked.connect(self.clear_button)
        self.check_name.clicked.connect(self.oncheck_name)
        self.check_pw.clicked.connect(self.oncheck_pw)

    def clear_button(self):
        window_xiugai.show()

    def oncheck_name(self):
        if self.check_name.isChecked():
            self.Edit_name.setText(global_user_info["admin"])
        else:
            self.Edit_name.setText("")

    def oncheck_pw(self):
        if self.check_pw.isChecked():
            self.Edit_pw.setText(global_user_info["password"])
        else:
            self.Edit_pw.setText("")

    def login_button(self):
        if self.Edit_name.text() == "":
            QMessageBox.warning(self, '警告', '用户名不能为空，请输入！')
        if self.Edit_pw.text() == "":
            QMessageBox.warning(self, '警告', '密码不能为空，请输入！')
            return None
        if (self.Edit_pw.text() == global_user_info["password"]) and self.Edit_name.text() == global_user_info["admin"]:
            Ui_Main.show()
        else:
            if self.Edit_name.text() != global_user_info["admin"]:
                QMessageBox.critical(self, '错误', '用户名错误！')
                self.Edit_name.clear()
            else:
                QMessageBox.critical(self, '错误', '密码错误！')
                self.Edit_pw.clear()
            return None

class Window_1(QMainWindow,Ui_Form):
    def __init__(self):
        super(Window_1,self).__init__()
        self.setupUi(self)
        self.btn_comein.clicked.connect(lambda: self.open_website("https://www.youdangzhe.com"))
    def open_website(self,url):
        try:
            webbrowser.open(url)
        except Exception as e:
            QMessageBox.critical(self, "错误", f"打开网站失败：{str(e)}")

class Window_2(QMainWindow,Ui_xiugai):
    def __init__(self):
        super(Window_2,self).__init__()
        self.setupUi(self)
        self.init()

    def init(self):
        self.btn_yes.clicked.connect(self.confirm_button)
        self.btn_no.clicked.connect(self.cancle_button)

    def confirm_button(self):
        new_name = self.edit_new_name.text().strip()
        new_pw = self.edit_new_pw.text().strip()
        if not new_name or not new_pw:
            QMessageBox.warning(self, '警告', '新用户名/密码不能为空！')
            return
        global_user_info["admin"] = new_name
        global_user_info["password"] = new_pw
        QMessageBox.information(self, '提示', '修改成功！请重新登录')
        self.edit_new_name.clear()
        self.edit_new_pw.clear()
        self.close()  # 修改成功后关闭修改窗口

    def cancle_button(self):
        # 清空修改窗口的输入框（修正原代码的控件名错误）
        self.edit_new_name.clear()
        self.edit_new_pw.clear()
        self.close()  # 取消后关闭修改窗口

if __name__ == '__main__':
    QtCore.QCoreApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling)  # 自适应分辨率
    app = QtWidgets.QApplication(sys.argv)
    window = login_window()
    Ui_Main = Window_1()  # 生成主窗口的实例
    window_xiugai = Window_2()
    window.show()
    sys.exit(app.exec_())