import local_db as db
# -*- coding: utf-8 -*-
"""
Created on Sat Aug 19 20:38:25 2023

@author: USER
"""


from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QLabel, QLineEdit, QMessageBox, QProgressDialog)
from PyQt5.QtCore import Qt
from PyQt5 import QtWidgets
import sys


class Example(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.resize(300,150)
        self.setWindowTitle("Loading")



        self.bt1 = QPushButton('开始',self)
        self.bt1.move(20,80)



        self.show()

        self.bt1.clicked.connect(self.showDialog)
    
    def showDialog(self):
        
        progress = QProgressDialog(self)
        progress.setWindowTitle("Loading")  
        progress.setLabelText("正在辨識中...")
        progress.setMinimumDuration(5)
        progress.setWindowModality(Qt.WindowModal)
        progress.setRange(0,0) 
        progress.setValue(1)
                

            
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    sys.exit(app.exec_())