# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'wind_tunnel_settings_viewoNpake.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QStackedWidget,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(941, 751)
        Form.setStyleSheet(u"QSlider{ margin: 0px;}\n"
"QSlider::groove:horizontal{\n"
"border-radius: 5px;\n"
"height: 10px;\n"
"margin: 0px;\n"
"}\n"
"QSlider::groove:horizontal:hover{ background-color: rgb(200, 200, 200)}\n"
"QSlider::handle:horizontal{\n"
"border: none;\n"
"height: 10px;\n"
"width: 10px;\n"
"margin:0px;\n"
"border-radius: 5px;\n"
"background-color:#1FA808;\n"
"}\n"
"QSlider::sub-page:horizontal {\n"
"background-color: rgb(160,160,160);\n"
"border-radius: 3px;\n"
" }\n"
"QSlider::add-page:horizontal {\n"
"background-color: rgb(190,190,190);\n"
"border-radius: 2px;\n"
" }\n"
"\n"
"QWidget{\n"
"background-color: rgb(250, 250, 250);\n"
"border-radius: 3px;\n"
"font: 11pt \\\"Yu Gothic UI\\\";\n"
"}\n"
"\n"
"QLineEdit {\n"
"	border: 1px solid rgb(180, 180, 180);\n"
"	border-radius: 5px;\n"
"	\n"
"}\n"
"QLineEdit:focus {\n"
"    border: 1px solid #4CAF50;\n"
"}\n"
"QPushButton {\n"
"    border-radius: 5px;\n"
"    border: 1px solid #4CAF50;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(230, 230, 230);\n"
""
                        "}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #729D1F;\n"
"}\n"
"\n"
"#widget, {\n"
"	border: 1px solid #ccc;\n"
"}")
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.widget_3 = QWidget(Form)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setMinimumSize(QSize(40, 40))
        self.widget_3.setMaximumSize(QSize(16777, 40))
        self.horizontalLayout_2 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_2.setSpacing(6)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(3, 3, 3, 3)
        self.pid_btn = QPushButton(self.widget_3)
        self.pid_btn.setObjectName(u"pid_btn")
        self.pid_btn.setMaximumSize(QSize(120, 35))

        self.horizontalLayout_2.addWidget(self.pid_btn)

        self.balances_btn = QPushButton(self.widget_3)
        self.balances_btn.setObjectName(u"balances_btn")
        self.balances_btn.setMaximumSize(QSize(120, 35))

        self.horizontalLayout_2.addWidget(self.balances_btn)

        self.acquisition_btn = QPushButton(self.widget_3)
        self.acquisition_btn.setObjectName(u"acquisition_btn")
        self.acquisition_btn.setMaximumSize(QSize(120, 35))

        self.horizontalLayout_2.addWidget(self.acquisition_btn)


        self.verticalLayout.addWidget(self.widget_3)

        self.stackedWidget = QStackedWidget(Form)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.pid_pg = QWidget()
        self.pid_pg.setObjectName(u"pid_pg")
        self.verticalLayout_2 = QVBoxLayout(self.pid_pg)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.pid_tw = QTableWidget(self.pid_pg)
        if (self.pid_tw.columnCount() < 3):
            self.pid_tw.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.pid_tw.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.pid_tw.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.pid_tw.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        if (self.pid_tw.rowCount() < 17):
            self.pid_tw.setRowCount(17)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(0, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(1, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(2, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(3, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(4, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(5, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(6, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(7, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(8, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(9, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(10, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(11, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(12, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(13, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(14, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(15, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.pid_tw.setVerticalHeaderItem(16, __qtablewidgetitem19)
        self.pid_tw.setObjectName(u"pid_tw")

        self.verticalLayout_2.addWidget(self.pid_tw)

        self.widget = QWidget(self.pid_pg)
        self.widget.setObjectName(u"widget")
        self.widget.setMinimumSize(QSize(0, 50))
        self.horizontalLayout = QHBoxLayout(self.widget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.widget_2 = QWidget(self.widget)
        self.widget_2.setObjectName(u"widget_2")

        self.horizontalLayout.addWidget(self.widget_2)

        self.default_pid_btn = QPushButton(self.widget)
        self.default_pid_btn.setObjectName(u"default_pid_btn")
        self.default_pid_btn.setMaximumSize(QSize(100, 35))

        self.horizontalLayout.addWidget(self.default_pid_btn)

        self.save_pid_btn = QPushButton(self.widget)
        self.save_pid_btn.setObjectName(u"save_pid_btn")
        self.save_pid_btn.setMaximumSize(QSize(100, 35))

        self.horizontalLayout.addWidget(self.save_pid_btn)


        self.verticalLayout_2.addWidget(self.widget)

        self.stackedWidget.addWidget(self.pid_pg)
        self.balances_pg = QWidget()
        self.balances_pg.setObjectName(u"balances_pg")
        self.verticalLayout_3 = QVBoxLayout(self.balances_pg)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.widget_8 = QWidget(self.balances_pg)
        self.widget_8.setObjectName(u"widget_8")
        self.widget_8.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_8 = QHBoxLayout(self.widget_8)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_4 = QLabel(self.widget_8)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_8.addWidget(self.label_4)

        self.load_coefs_le = QLineEdit(self.widget_8)
        self.load_coefs_le.setObjectName(u"load_coefs_le")
        self.load_coefs_le.setMaximumSize(QSize(16777215, 30))

        self.horizontalLayout_8.addWidget(self.load_coefs_le)

        self.load_coefs_btn = QPushButton(self.widget_8)
        self.load_coefs_btn.setObjectName(u"load_coefs_btn")
        self.load_coefs_btn.setMinimumSize(QSize(30, 30))
        self.load_coefs_btn.setMaximumSize(QSize(30, 30))
        self.load_coefs_btn.setIconSize(QSize(30, 30))

        self.horizontalLayout_8.addWidget(self.load_coefs_btn)


        self.verticalLayout_3.addWidget(self.widget_8)

        self.coefficient_tw = QTableWidget(self.balances_pg)
        if (self.coefficient_tw.columnCount() < 6):
            self.coefficient_tw.setColumnCount(6)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.coefficient_tw.setHorizontalHeaderItem(0, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.coefficient_tw.setHorizontalHeaderItem(1, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.coefficient_tw.setHorizontalHeaderItem(2, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.coefficient_tw.setHorizontalHeaderItem(3, __qtablewidgetitem23)
        __qtablewidgetitem24 = QTableWidgetItem()
        self.coefficient_tw.setHorizontalHeaderItem(4, __qtablewidgetitem24)
        __qtablewidgetitem25 = QTableWidgetItem()
        self.coefficient_tw.setHorizontalHeaderItem(5, __qtablewidgetitem25)
        if (self.coefficient_tw.rowCount() < 7):
            self.coefficient_tw.setRowCount(7)
        __qtablewidgetitem26 = QTableWidgetItem()
        self.coefficient_tw.setVerticalHeaderItem(0, __qtablewidgetitem26)
        __qtablewidgetitem27 = QTableWidgetItem()
        self.coefficient_tw.setVerticalHeaderItem(1, __qtablewidgetitem27)
        __qtablewidgetitem28 = QTableWidgetItem()
        self.coefficient_tw.setVerticalHeaderItem(2, __qtablewidgetitem28)
        __qtablewidgetitem29 = QTableWidgetItem()
        self.coefficient_tw.setVerticalHeaderItem(3, __qtablewidgetitem29)
        __qtablewidgetitem30 = QTableWidgetItem()
        self.coefficient_tw.setVerticalHeaderItem(4, __qtablewidgetitem30)
        __qtablewidgetitem31 = QTableWidgetItem()
        self.coefficient_tw.setVerticalHeaderItem(5, __qtablewidgetitem31)
        __qtablewidgetitem32 = QTableWidgetItem()
        self.coefficient_tw.setVerticalHeaderItem(6, __qtablewidgetitem32)
        self.coefficient_tw.setObjectName(u"coefficient_tw")
        self.coefficient_tw.setMaximumSize(QSize(16777215, 245))

        self.verticalLayout_3.addWidget(self.coefficient_tw)

        self.widget_5 = QWidget(self.balances_pg)
        self.widget_5.setObjectName(u"widget_5")
        self.widget_5.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_6 = QHBoxLayout(self.widget_5)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.widget_6 = QWidget(self.widget_5)
        self.widget_6.setObjectName(u"widget_6")

        self.horizontalLayout_6.addWidget(self.widget_6)

        self.default_balance_btn = QPushButton(self.widget_5)
        self.default_balance_btn.setObjectName(u"default_balance_btn")
        self.default_balance_btn.setMaximumSize(QSize(100, 35))

        self.horizontalLayout_6.addWidget(self.default_balance_btn)

        self.save_balance_btn = QPushButton(self.widget_5)
        self.save_balance_btn.setObjectName(u"save_balance_btn")
        self.save_balance_btn.setMaximumSize(QSize(100, 35))

        self.horizontalLayout_6.addWidget(self.save_balance_btn)


        self.verticalLayout_3.addWidget(self.widget_5)

        self.widget_4 = QWidget(self.balances_pg)
        self.widget_4.setObjectName(u"widget_4")

        self.verticalLayout_3.addWidget(self.widget_4)

        self.stackedWidget.addWidget(self.balances_pg)
        self.acquisition_pg = QWidget()
        self.acquisition_pg.setObjectName(u"acquisition_pg")
        self.verticalLayout_4 = QVBoxLayout(self.acquisition_pg)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.widget_9 = QWidget(self.acquisition_pg)
        self.widget_9.setObjectName(u"widget_9")
        self.widget_9.setMaximumSize(QSize(800, 50))
        self.horizontalLayout_10 = QHBoxLayout(self.widget_9)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_5 = QLabel(self.widget_9)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_10.addWidget(self.label_5)

        self.tenso_frequency_le = QLineEdit(self.widget_9)
        self.tenso_frequency_le.setObjectName(u"tenso_frequency_le")
        self.tenso_frequency_le.setMaximumSize(QSize(70, 30))

        self.horizontalLayout_10.addWidget(self.tenso_frequency_le)

        self.tenso_frequency_bnt = QPushButton(self.widget_9)
        self.tenso_frequency_bnt.setObjectName(u"tenso_frequency_bnt")
        self.tenso_frequency_bnt.setMaximumSize(QSize(70, 30))

        self.horizontalLayout_10.addWidget(self.tenso_frequency_bnt)

        self.label = QLabel(self.widget_9)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_10.addWidget(self.label)

        self.tenso_cur_acq = QLabel(self.widget_9)
        self.tenso_cur_acq.setObjectName(u"tenso_cur_acq")
        self.tenso_cur_acq.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_10.addWidget(self.tenso_cur_acq)

        self.label_14 = QLabel(self.widget_9)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setMaximumSize(QSize(30, 16777215))

        self.horizontalLayout_10.addWidget(self.label_14)


        self.verticalLayout_4.addWidget(self.widget_9)

        self.widget_11 = QWidget(self.acquisition_pg)
        self.widget_11.setObjectName(u"widget_11")
        self.widget_11.setMaximumSize(QSize(800, 50))
        self.horizontalLayout_11 = QHBoxLayout(self.widget_11)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_6 = QLabel(self.widget_11)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_11.addWidget(self.label_6)

        self.tlaskan_1_frequency_le = QLineEdit(self.widget_11)
        self.tlaskan_1_frequency_le.setObjectName(u"tlaskan_1_frequency_le")
        self.tlaskan_1_frequency_le.setMaximumSize(QSize(70, 30))

        self.horizontalLayout_11.addWidget(self.tlaskan_1_frequency_le)

        self.tlaskan_1_frequency_bnt = QPushButton(self.widget_11)
        self.tlaskan_1_frequency_bnt.setObjectName(u"tlaskan_1_frequency_bnt")
        self.tlaskan_1_frequency_bnt.setMaximumSize(QSize(70, 30))

        self.horizontalLayout_11.addWidget(self.tlaskan_1_frequency_bnt)

        self.label_2 = QLabel(self.widget_11)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_11.addWidget(self.label_2)

        self.tlaskan_1_cur_acq = QLabel(self.widget_11)
        self.tlaskan_1_cur_acq.setObjectName(u"tlaskan_1_cur_acq")
        self.tlaskan_1_cur_acq.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_11.addWidget(self.tlaskan_1_cur_acq)

        self.label_18 = QLabel(self.widget_11)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setMaximumSize(QSize(30, 16777215))

        self.horizontalLayout_11.addWidget(self.label_18)


        self.verticalLayout_4.addWidget(self.widget_11)

        self.widget_12 = QWidget(self.acquisition_pg)
        self.widget_12.setObjectName(u"widget_12")
        self.widget_12.setMaximumSize(QSize(800, 50))
        self.horizontalLayout_12 = QHBoxLayout(self.widget_12)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_7 = QLabel(self.widget_12)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_12.addWidget(self.label_7)

        self.tlaskan_2_frequency_le = QLineEdit(self.widget_12)
        self.tlaskan_2_frequency_le.setObjectName(u"tlaskan_2_frequency_le")
        self.tlaskan_2_frequency_le.setMaximumSize(QSize(70, 30))

        self.horizontalLayout_12.addWidget(self.tlaskan_2_frequency_le)

        self.tlaskan_2_frequency_bnt_3 = QPushButton(self.widget_12)
        self.tlaskan_2_frequency_bnt_3.setObjectName(u"tlaskan_2_frequency_bnt_3")
        self.tlaskan_2_frequency_bnt_3.setMaximumSize(QSize(70, 30))

        self.horizontalLayout_12.addWidget(self.tlaskan_2_frequency_bnt_3)

        self.label_3 = QLabel(self.widget_12)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_12.addWidget(self.label_3)

        self.tlaskan_2_cur_acq = QLabel(self.widget_12)
        self.tlaskan_2_cur_acq.setObjectName(u"tlaskan_2_cur_acq")
        self.tlaskan_2_cur_acq.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_12.addWidget(self.tlaskan_2_cur_acq)

        self.label_20 = QLabel(self.widget_12)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setMaximumSize(QSize(30, 16777215))

        self.horizontalLayout_12.addWidget(self.label_20)


        self.verticalLayout_4.addWidget(self.widget_12)

        self.widget_13 = QWidget(self.acquisition_pg)
        self.widget_13.setObjectName(u"widget_13")
        self.widget_13.setMaximumSize(QSize(800, 50))
        self.horizontalLayout_13 = QHBoxLayout(self.widget_13)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_8 = QLabel(self.widget_13)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_13.addWidget(self.label_8)

        self.tunnel_frequency_le = QLineEdit(self.widget_13)
        self.tunnel_frequency_le.setObjectName(u"tunnel_frequency_le")
        self.tunnel_frequency_le.setMaximumSize(QSize(70, 30))

        self.horizontalLayout_13.addWidget(self.tunnel_frequency_le)

        self.tunnel_frequency_bnt = QPushButton(self.widget_13)
        self.tunnel_frequency_bnt.setObjectName(u"tunnel_frequency_bnt")
        self.tunnel_frequency_bnt.setMaximumSize(QSize(70, 30))

        self.horizontalLayout_13.addWidget(self.tunnel_frequency_bnt)

        self.label_9 = QLabel(self.widget_13)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_13.addWidget(self.label_9)

        self.tunnel_cur_acq = QLabel(self.widget_13)
        self.tunnel_cur_acq.setObjectName(u"tunnel_cur_acq")
        self.tunnel_cur_acq.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_13.addWidget(self.tunnel_cur_acq)

        self.label_19 = QLabel(self.widget_13)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setMaximumSize(QSize(30, 16777215))

        self.horizontalLayout_13.addWidget(self.label_19)


        self.verticalLayout_4.addWidget(self.widget_13)

        self.widget_7 = QWidget(self.acquisition_pg)
        self.widget_7.setObjectName(u"widget_7")

        self.verticalLayout_4.addWidget(self.widget_7)

        self.stackedWidget.addWidget(self.acquisition_pg)

        self.verticalLayout.addWidget(self.stackedWidget)


        self.retranslateUi(Form)

        self.stackedWidget.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.pid_btn.setText(QCoreApplication.translate("Form", u"PID", None))
        self.balances_btn.setText(QCoreApplication.translate("Form", u"Balances", None))
        self.acquisition_btn.setText(QCoreApplication.translate("Form", u"Acquisition Rate", None))
        ___qtablewidgetitem = self.pid_tw.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Default", None))
        ___qtablewidgetitem1 = self.pid_tw.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Current", None))
        ___qtablewidgetitem2 = self.pid_tw.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Requested", None))
        ___qtablewidgetitem3 = self.pid_tw.verticalHeaderItem(0)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Quantization noise clipping", None))
        ___qtablewidgetitem4 = self.pid_tw.verticalHeaderItem(1)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Kalman Q parameter", None))
        ___qtablewidgetitem5 = self.pid_tw.verticalHeaderItem(2)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Kalman R parameter", None))
        ___qtablewidgetitem6 = self.pid_tw.verticalHeaderItem(3)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("Form", u"Enable adaptive Kp for PID", None))
        ___qtablewidgetitem7 = self.pid_tw.verticalHeaderItem(4)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("Form", u"Adaptive Kp PID \u2013 low speed", None))
        ___qtablewidgetitem8 = self.pid_tw.verticalHeaderItem(5)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("Form", u"Adaptive Kp PID \u2013 value for low speed", None))
        ___qtablewidgetitem9 = self.pid_tw.verticalHeaderItem(6)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("Form", u"Adaptive Kp PID \u2013 high speed", None))
        ___qtablewidgetitem10 = self.pid_tw.verticalHeaderItem(7)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("Form", u"Adaptive Kp PID \u2013 value for high speed", None))
        ___qtablewidgetitem11 = self.pid_tw.verticalHeaderItem(8)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("Form", u"PID Kp parameter", None))
        ___qtablewidgetitem12 = self.pid_tw.verticalHeaderItem(9)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("Form", u"PID Ti parameter", None))
        ___qtablewidgetitem13 = self.pid_tw.verticalHeaderItem(10)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("Form", u"PID Td parameter", None))
        ___qtablewidgetitem14 = self.pid_tw.verticalHeaderItem(11)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("Form", u"PID deadband", None))
        ___qtablewidgetitem15 = self.pid_tw.verticalHeaderItem(12)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("Form", u"D\u2011term filter coefficient", None))
        ___qtablewidgetitem16 = self.pid_tw.verticalHeaderItem(13)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("Form", u"Enable D\u2011term calculation from Process Value", None))
        ___qtablewidgetitem17 = self.pid_tw.verticalHeaderItem(14)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("Form", u"Enable P\u2011term calculation from Process Value", None))
        ___qtablewidgetitem18 = self.pid_tw.verticalHeaderItem(15)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("Form", u"Enable Feed Forward", None))
        ___qtablewidgetitem19 = self.pid_tw.verticalHeaderItem(16)
        ___qtablewidgetitem19.setText(QCoreApplication.translate("Form", u"Feed Forward for step change", None))
        self.default_pid_btn.setText(QCoreApplication.translate("Form", u"Default ", None))
        self.save_pid_btn.setText(QCoreApplication.translate("Form", u"Save", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Load from excel:", None))
        self.load_coefs_btn.setText("")
        ___qtablewidgetitem20 = self.coefficient_tw.horizontalHeaderItem(0)
        ___qtablewidgetitem20.setText(QCoreApplication.translate("Form", u"Fx", None))
        ___qtablewidgetitem21 = self.coefficient_tw.horizontalHeaderItem(1)
        ___qtablewidgetitem21.setText(QCoreApplication.translate("Form", u"Fy", None))
        ___qtablewidgetitem22 = self.coefficient_tw.horizontalHeaderItem(2)
        ___qtablewidgetitem22.setText(QCoreApplication.translate("Form", u"Fz", None))
        ___qtablewidgetitem23 = self.coefficient_tw.horizontalHeaderItem(3)
        ___qtablewidgetitem23.setText(QCoreApplication.translate("Form", u"Mx", None))
        ___qtablewidgetitem24 = self.coefficient_tw.horizontalHeaderItem(4)
        ___qtablewidgetitem24.setText(QCoreApplication.translate("Form", u"My", None))
        ___qtablewidgetitem25 = self.coefficient_tw.horizontalHeaderItem(5)
        ___qtablewidgetitem25.setText(QCoreApplication.translate("Form", u"Mz", None))
        ___qtablewidgetitem26 = self.coefficient_tw.verticalHeaderItem(0)
        ___qtablewidgetitem26.setText(QCoreApplication.translate("Form", u"S1", None))
        ___qtablewidgetitem27 = self.coefficient_tw.verticalHeaderItem(1)
        ___qtablewidgetitem27.setText(QCoreApplication.translate("Form", u"S2", None))
        ___qtablewidgetitem28 = self.coefficient_tw.verticalHeaderItem(2)
        ___qtablewidgetitem28.setText(QCoreApplication.translate("Form", u"S3", None))
        ___qtablewidgetitem29 = self.coefficient_tw.verticalHeaderItem(3)
        ___qtablewidgetitem29.setText(QCoreApplication.translate("Form", u"S4", None))
        ___qtablewidgetitem30 = self.coefficient_tw.verticalHeaderItem(4)
        ___qtablewidgetitem30.setText(QCoreApplication.translate("Form", u"S5", None))
        ___qtablewidgetitem31 = self.coefficient_tw.verticalHeaderItem(5)
        ___qtablewidgetitem31.setText(QCoreApplication.translate("Form", u"S6", None))
        ___qtablewidgetitem32 = self.coefficient_tw.verticalHeaderItem(6)
        ___qtablewidgetitem32.setText(QCoreApplication.translate("Form", u"offset", None))
        self.default_balance_btn.setText(QCoreApplication.translate("Form", u"Default", None))
        self.save_balance_btn.setText(QCoreApplication.translate("Form", u"Save", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Tenso scan saving frequency:", None))
        self.tenso_frequency_le.setText("")
        self.tenso_frequency_le.setPlaceholderText(QCoreApplication.translate("Form", u"1-200", None))
        self.tenso_frequency_bnt.setText(QCoreApplication.translate("Form", u"Set", None))
        self.label.setText(QCoreApplication.translate("Form", u"Currently:", None))
        self.tenso_cur_acq.setText(QCoreApplication.translate("Form", u"100", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"Hz", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Pressue device 1 saving frequency:", None))
        self.tlaskan_1_frequency_le.setPlaceholderText(QCoreApplication.translate("Form", u"1-50", None))
        self.tlaskan_1_frequency_bnt.setText(QCoreApplication.translate("Form", u"Set", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Currently:", None))
        self.tlaskan_1_cur_acq.setText(QCoreApplication.translate("Form", u"25", None))
        self.label_18.setText(QCoreApplication.translate("Form", u"Hz", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"Pressue device 2 saving frequency:", None))
        self.tlaskan_2_frequency_le.setPlaceholderText(QCoreApplication.translate("Form", u"1-50", None))
        self.tlaskan_2_frequency_bnt_3.setText(QCoreApplication.translate("Form", u"Set", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Currently:", None))
        self.tlaskan_2_cur_acq.setText(QCoreApplication.translate("Form", u"25", None))
        self.label_20.setText(QCoreApplication.translate("Form", u"Hz", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Tunnel data saving frequency:", None))
        self.tunnel_frequency_le.setPlaceholderText(QCoreApplication.translate("Form", u"1-10", None))
        self.tunnel_frequency_bnt.setText(QCoreApplication.translate("Form", u"Set", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"Currently:", None))
        self.tunnel_cur_acq.setText(QCoreApplication.translate("Form", u"10", None))
        self.label_19.setText(QCoreApplication.translate("Form", u"Hz", None))
    # retranslateUi

