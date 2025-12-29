import shutil
import string
import sys
import os
import pandas as pd
from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog
import logging
# 创建一个logger对象
logger = logging.getLogger('my_logger')
# 设置记录级别为DEBUG
logger.setLevel(logging.DEBUG)
# 创建一个文件输出Handler，将Log记录输出到文件
file_handler = logging.FileHandler('my_log.log')
# 设置文件输出Handler的记录级别为DEBUG
file_handler.setLevel(logging.DEBUG)
# 创建一个格式化器
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
# 将格式化器绑定到文件输出Handler
file_handler.setFormatter(formatter)
# 将文件输出Handler添加到logger对象中
logger.addHandler(file_handler)

import untitled

class MainWindow(QMainWindow):

    def __init__(self, parent=None):
        super(QMainWindow, self).__init__(parent)
        self.ui = untitled.Ui_MainWindow()
        self.ui.setupUi(self)
        self.openFileName = ''
        self.fileName = ''
        self.saveFileName = ''

    def pbOpen_clicked(self):
        self.openFileName = QFileDialog.getOpenFileName()[0]
        self.ui.leOpenFileName.setText(self.openFileName)
        self.ui.gwPre.setStyleSheet("image: url(" + self.openFileName + ");\n"
"border-image: url(" + self.openFileName + ");")

    def pbSave_clicked(self):
        self.saveFileName = QFileDialog.getSaveFileName()[0]
        self.ui.leSaveFileName.setText(self.saveFileName)
        shutil.copyfile(self.fileName, self.saveFileName)

    def pbIndentify_clicked(self):
        if os.path.exists("../result/a"):
            shutil.rmtree("../result/a")
        fname = os.path.basename(self.openFileName)
        self.fileName = "../result/a/" + fname
        cmd = "python ../detect.py --source {} --weights ../runs/train/exp4/weights/best.pt --save-csv --project ../result --name a".format(self.openFileName)
        os.system(cmd)
        print(self.fileName)
        self.ui.gwAfter.setStyleSheet("image: url(" + self.fileName + ");\n"
"border-image: url(" + self.fileName + ");")
        csvFileName = "../result/a/" + "predictions.csv"
        df = pd.read_csv(csvFileName, names=["name", "category", "accuracy"])
        line = df.iloc[df['accuracy'].argmax()]
        str = "The image contains {}\n".format(line['category'])
        self.ui.textEdit.append(str)
        logger.info(str)

if __name__ == '__main__':
    myapp = QApplication(sys.argv)
    myDlg = MainWindow()
    myDlg.show()
    sys.exit(myapp.exec_())