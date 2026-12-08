import os
import sys
import traceback
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import QLockFile
os.chdir(Path(__file__).resolve().parent)
import _login_

app = QApplication(sys.argv)
lock = QLockFile(str(Path(__file__).parent / 'data' / 'app.lock'))
if not lock.tryLock(100):
    QMessageBox.information(None, '系統已開啟', '系統已在執行，請查看已開啟的視窗。')
    sys.exit(0)
def report(kind, value, trace):
    traceback.print_exception(kind, value, trace)
    QMessageBox.critical(None, '操作未完成', str(value))
sys.excepthook = report
window = _login_.loginFrame()
window.show()
sys.exit(app.exec_())
