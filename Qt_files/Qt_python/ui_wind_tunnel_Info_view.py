
################################################################################
## Form generated from reading UI file 'wind_tunnel_Info_viewuSYbJV.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import QCoreApplication, QMetaObject, QRect, QSize, Qt
from PySide6.QtGui import QCursor
from PySide6.QtWidgets import (
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from Gui.Custom_widgets.radio_button import DrawnRadioButton
from Gui.Custom_widgets.toggle import AnimatedToggle


class Ui_Form:
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName("Form")
        Form.resize(550, 843)
        Form.setMaximumSize(QSize(600, 16777215))
        Form.setStyleSheet("QSlider{ margin: 0px;}\n"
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
"#widget_200, #widget_201, #widget_202, #widget_203, #widget_204, #widget_205, #widget_206, #widget_207, #widget_208, #widget_209, #temp_engine_lbl, #average_temp_lbl , #pressure_lbl, #wind_velocity_lbl, #frequency_lbl{\n"
"	border: 1px solid #ccc;\n"
"}")
        self.verticalLayout_4 = QVBoxLayout(Form)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.widget = QWidget(Form)
        self.widget.setObjectName("widget")
        self.widget.setMinimumSize(QSize(540, 0))
        self.widget.setMaximumSize(QSize(540, 16777215))
        self.verticalLayout = QVBoxLayout(self.widget)
        self.verticalLayout.setObjectName("verticalLayout")
        self.verticalLayout.setContentsMargins(3, -1, 3, 3)
        self.widget_6 = QWidget(self.widget)
        self.widget_6.setObjectName("widget_6")
        self.widget_6.setMinimumSize(QSize(0, 100))
        self.widget_6.setMaximumSize(QSize(16777215, 120))
        self.widget_6.setStyleSheet("QWidget{\n"
"	background-color: #ccc;\n"
"}\n"
"QPushButton {\n"
"    border-radius: 5px;\n"
"    border: 1px solid #4CAF50;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(230, 230, 230);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #729D1F;\n"
"}")
        self.verticalLayout_7 = QVBoxLayout(self.widget_6)
        self.verticalLayout_7.setObjectName("verticalLayout_7")
        self.widget_8 = QWidget(self.widget_6)
        self.widget_8.setObjectName("widget_8")
        self.horizontalLayout_12 = QHBoxLayout(self.widget_8)
        self.horizontalLayout_12.setObjectName("horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.dir_path_line = QLineEdit(self.widget_8)
        self.dir_path_line.setObjectName("dir_path_line")
        self.dir_path_line.setMinimumSize(QSize(0, 30))
        self.dir_path_line.setReadOnly(True)

        self.horizontalLayout_12.addWidget(self.dir_path_line)

        self.change_dir_btn = QPushButton(self.widget_8)
        self.change_dir_btn.setObjectName("change_dir_btn")
        self.change_dir_btn.setMaximumSize(QSize(30, 30))
        self.change_dir_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_12.addWidget(self.change_dir_btn)

        self.start_saving_btn = QPushButton(self.widget_8)
        self.start_saving_btn.setObjectName("start_saving_btn")
        self.start_saving_btn.setMinimumSize(QSize(90, 30))

        self.horizontalLayout_12.addWidget(self.start_saving_btn)

        self.stop_saving_btn = QPushButton(self.widget_8)
        self.stop_saving_btn.setObjectName("stop_saving_btn")
        self.stop_saving_btn.setMinimumSize(QSize(90, 30))

        self.horizontalLayout_12.addWidget(self.stop_saving_btn)


        self.verticalLayout_7.addWidget(self.widget_8)

        self.widget_9 = QWidget(self.widget_6)
        self.widget_9.setObjectName("widget_9")
        self.horizontalLayout_3 = QHBoxLayout(self.widget_9)
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.file_name_le = QLineEdit(self.widget_9)
        self.file_name_le.setObjectName("file_name_le")
        self.file_name_le.setEnabled(True)
        self.file_name_le.setMinimumSize(QSize(0, 30))
        self.file_name_le.setMaximumSize(QSize(200, 16777215))
        self.file_name_le.setReadOnly(False)

        self.horizontalLayout_3.addWidget(self.file_name_le)

        self.set_name_btn = QPushButton(self.widget_9)
        self.set_name_btn.setObjectName("set_name_btn")
        self.set_name_btn.setMinimumSize(QSize(75, 30))

        self.horizontalLayout_3.addWidget(self.set_name_btn)

        self.save_timer_le = QLineEdit(self.widget_9)
        self.save_timer_le.setObjectName("save_timer_le")
        self.save_timer_le.setMinimumSize(QSize(0, 30))
        self.save_timer_le.setMaximumSize(QSize(80, 16777215))

        self.horizontalLayout_3.addWidget(self.save_timer_le)

        self.save_timer_chb = AnimatedToggle(self.widget_9)
        self.save_timer_chb.setObjectName("save_timer_chb")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.save_timer_chb.sizePolicy().hasHeightForWidth())
        self.save_timer_chb.setSizePolicy(sizePolicy)
        self.save_timer_chb.setMinimumSize(QSize(60, 0))
        self.save_timer_chb.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_3.addWidget(self.save_timer_chb)

        self.label_7 = QLabel(self.widget_9)
        self.label_7.setObjectName("label_7")

        self.horizontalLayout_3.addWidget(self.label_7)


        self.verticalLayout_7.addWidget(self.widget_9)


        self.verticalLayout.addWidget(self.widget_6)

        self.widget_37 = QWidget(self.widget)
        self.widget_37.setObjectName("widget_37")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.widget_37.sizePolicy().hasHeightForWidth())
        self.widget_37.setSizePolicy(sizePolicy1)
        self.widget_37.setMinimumSize(QSize(0, 0))
        self.widget_37.setStyleSheet("QLabel {\n"
"    background-color: #FF3636;\n"
"    border-radius: 7px;\n"
"    color: white; /* Optional: makes the text readable on red */\n"
"}\n"
"")
        self.verticalLayout_9 = QVBoxLayout(self.widget_37)
        self.verticalLayout_9.setSpacing(3)
        self.verticalLayout_9.setObjectName("verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.plc_not_connected_lbl = QLabel(self.widget_37)
        self.plc_not_connected_lbl.setObjectName("plc_not_connected_lbl")
        self.plc_not_connected_lbl.setMinimumSize(QSize(0, 25))
        self.plc_not_connected_lbl.setMaximumSize(QSize(16777215, 25))
        self.plc_not_connected_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_9.addWidget(self.plc_not_connected_lbl)


        self.verticalLayout.addWidget(self.widget_37)

        self.widget_4 = QWidget(self.widget)
        self.widget_4.setObjectName("widget_4")
        self.widget_4.setMaximumSize(QSize(16777215, 70))
        self.widget_4.setStyleSheet("")
        self.horizontalLayout_2 = QHBoxLayout(self.widget_4)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.connect_tunel_btn = QPushButton(self.widget_4)
        self.connect_tunel_btn.setObjectName("connect_tunel_btn")
        self.connect_tunel_btn.setMinimumSize(QSize(0, 40))
        self.connect_tunel_btn.setMaximumSize(QSize(180, 16777215))

        self.horizontalLayout_2.addWidget(self.connect_tunel_btn)

        self.disconnect_tunnel_btn = QPushButton(self.widget_4)
        self.disconnect_tunnel_btn.setObjectName("disconnect_tunnel_btn")
        self.disconnect_tunnel_btn.setMinimumSize(QSize(0, 40))
        self.disconnect_tunnel_btn.setMaximumSize(QSize(180, 40))

        self.horizontalLayout_2.addWidget(self.disconnect_tunnel_btn)


        self.verticalLayout.addWidget(self.widget_4)

        self.widget_40 = QWidget(self.widget)
        self.widget_40.setObjectName("widget_40")
        self.widget_40.setMinimumSize(QSize(0, 35))
        self.widget_40.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout = QHBoxLayout(self.widget_40)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.horizontalLayout.setContentsMargins(3, 3, 3, 3)
        self.widget_20 = QWidget(self.widget_40)
        self.widget_20.setObjectName("widget_20")
        self.horizontalLayout_8 = QHBoxLayout(self.widget_20)
        self.horizontalLayout_8.setObjectName("horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.widget_20)
        self.label.setObjectName("label")
        self.label.setMaximumSize(QSize(63, 16777215))
        self.label.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_8.addWidget(self.label)

        self.temp_lbl = QLabel(self.widget_20)
        self.temp_lbl.setObjectName("temp_lbl")
        self.temp_lbl.setMaximumSize(QSize(45, 16777215))

        self.horizontalLayout_8.addWidget(self.temp_lbl)

        self.label_12 = QLabel(self.widget_20)
        self.label_12.setObjectName("label_12")
        self.label_12.setMaximumSize(QSize(35, 16777215))

        self.horizontalLayout_8.addWidget(self.label_12)


        self.horizontalLayout.addWidget(self.widget_20)

        self.widget_5 = QWidget(self.widget_40)
        self.widget_5.setObjectName("widget_5")
        self.horizontalLayout_10 = QHBoxLayout(self.widget_5)
        self.horizontalLayout_10.setObjectName("horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.widget_5)
        self.label_2.setObjectName("label_2")

        self.horizontalLayout_10.addWidget(self.label_2)

        self.atm_pressure_lbl = QLabel(self.widget_5)
        self.atm_pressure_lbl.setObjectName("atm_pressure_lbl")

        self.horizontalLayout_10.addWidget(self.atm_pressure_lbl)

        self.label_4 = QLabel(self.widget_5)
        self.label_4.setObjectName("label_4")

        self.horizontalLayout_10.addWidget(self.label_4)


        self.horizontalLayout.addWidget(self.widget_5)

        self.widget_7 = QWidget(self.widget_40)
        self.widget_7.setObjectName("widget_7")
        self.horizontalLayout_11 = QHBoxLayout(self.widget_7)
        self.horizontalLayout_11.setObjectName("horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.label_5 = QLabel(self.widget_7)
        self.label_5.setObjectName("label_5")

        self.horizontalLayout_11.addWidget(self.label_5)

        self.humidity_lbl = QLabel(self.widget_7)
        self.humidity_lbl.setObjectName("humidity_lbl")

        self.horizontalLayout_11.addWidget(self.humidity_lbl)

        self.label_9 = QLabel(self.widget_7)
        self.label_9.setObjectName("label_9")

        self.horizontalLayout_11.addWidget(self.label_9)


        self.horizontalLayout.addWidget(self.widget_7)


        self.verticalLayout.addWidget(self.widget_40)

        self.widget_11 = QWidget(self.widget)
        self.widget_11.setObjectName("widget_11")
        self.verticalLayout_2 = QVBoxLayout(self.widget_11)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(9, 9, 9, 9)
        self.widget_25 = QWidget(self.widget_11)
        self.widget_25.setObjectName("widget_25")
        self.widget_25.setMaximumSize(QSize(16777215, 30))
        self.horizontalLayout_14 = QHBoxLayout(self.widget_25)
        self.horizontalLayout_14.setObjectName("horizontalLayout_14")
        self.horizontalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.label_3 = QLabel(self.widget_25)
        self.label_3.setObjectName("label_3")
        self.label_3.setMaximumSize(QSize(16777215, 25))

        self.horizontalLayout_14.addWidget(self.label_3)

        self.label_13 = QLabel(self.widget_25)
        self.label_13.setObjectName("label_13")
        self.label_13.setMaximumSize(QSize(16777215, 25))

        self.horizontalLayout_14.addWidget(self.label_13)


        self.verticalLayout_2.addWidget(self.widget_25)

        self.widget_13 = QWidget(self.widget_11)
        self.widget_13.setObjectName("widget_13")
        self.horizontalLayout_5 = QHBoxLayout(self.widget_13)
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.label_6 = QLabel(self.widget_13)
        self.label_6.setObjectName("label_6")
        self.label_6.setMaximumSize(QSize(100, 16777215))
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.label_6)

        self.wind_velocity_lbl = QLabel(self.widget_13)
        self.wind_velocity_lbl.setObjectName("wind_velocity_lbl")
        self.wind_velocity_lbl.setMinimumSize(QSize(140, 0))
        self.wind_velocity_lbl.setMaximumSize(QSize(16777215, 70))
        self.wind_velocity_lbl.setStyleSheet("")
        self.wind_velocity_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_5.addWidget(self.wind_velocity_lbl)

        self.label_14 = QLabel(self.widget_13)
        self.label_14.setObjectName("label_14")
        self.label_14.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.label_14)

        self.average_temp_lbl = QLabel(self.widget_13)
        self.average_temp_lbl.setObjectName("average_temp_lbl")
        self.average_temp_lbl.setMinimumSize(QSize(140, 0))
        self.average_temp_lbl.setMaximumSize(QSize(16777215, 70))
        self.average_temp_lbl.setStyleSheet("")
        self.average_temp_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_5.addWidget(self.average_temp_lbl)


        self.verticalLayout_2.addWidget(self.widget_13)


        self.verticalLayout.addWidget(self.widget_11)

        self.widget_12 = QWidget(self.widget)
        self.widget_12.setObjectName("widget_12")
        self.widget_12.setMaximumSize(QSize(16777215, 16777215))
        self.verticalLayout_3 = QVBoxLayout(self.widget_12)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(9, 9, 9, 9)
        self.widget_14 = QWidget(self.widget_12)
        self.widget_14.setObjectName("widget_14")
        self.widget_14.setMaximumSize(QSize(16777215, 30))
        self.horizontalLayout_13 = QHBoxLayout(self.widget_14)
        self.horizontalLayout_13.setObjectName("horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.label_22 = QLabel(self.widget_14)
        self.label_22.setObjectName("label_22")
        self.label_22.setMaximumSize(QSize(16777215, 25))

        self.horizontalLayout_13.addWidget(self.label_22)

        self.label_8 = QLabel(self.widget_14)
        self.label_8.setObjectName("label_8")
        self.label_8.setMaximumSize(QSize(16777215, 25))

        self.horizontalLayout_13.addWidget(self.label_8)


        self.verticalLayout_3.addWidget(self.widget_14)

        self.widget_3 = QWidget(self.widget_12)
        self.widget_3.setObjectName("widget_3")
        self.horizontalLayout_4 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.label_23 = QLabel(self.widget_3)
        self.label_23.setObjectName("label_23")
        self.label_23.setMaximumSize(QSize(100, 16777215))
        self.label_23.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_23)

        self.frequency_lbl = QLabel(self.widget_3)
        self.frequency_lbl.setObjectName("frequency_lbl")
        self.frequency_lbl.setMinimumSize(QSize(140, 40))
        self.frequency_lbl.setMaximumSize(QSize(16777215, 70))
        self.frequency_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_4.addWidget(self.frequency_lbl)

        self.label_10 = QLabel(self.widget_3)
        self.label_10.setObjectName("label_10")
        self.label_10.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_10)

        self.pressure_lbl = QLabel(self.widget_3)
        self.pressure_lbl.setObjectName("pressure_lbl")
        self.pressure_lbl.setMinimumSize(QSize(140, 0))
        self.pressure_lbl.setMaximumSize(QSize(16777215, 70))
        self.pressure_lbl.setStyleSheet("")
        self.pressure_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_4.addWidget(self.pressure_lbl)


        self.verticalLayout_3.addWidget(self.widget_3)


        self.verticalLayout.addWidget(self.widget_12)

        self.widget_10 = QWidget(self.widget)
        self.widget_10.setObjectName("widget_10")
        self.verticalLayout_8 = QVBoxLayout(self.widget_10)
        self.verticalLayout_8.setObjectName("verticalLayout_8")
        self.widget_18 = QWidget(self.widget_10)
        self.widget_18.setObjectName("widget_18")
        self.gridLayout = QGridLayout(self.widget_18)
        self.gridLayout.setObjectName("gridLayout")
        self.set_velocity_rb = DrawnRadioButton(self.widget_18)
        self.set_velocity_rb.setObjectName("set_velocity_rb")
        self.set_velocity_rb.setMinimumSize(QSize(200, 0))
        self.set_velocity_rb.setCheckable(True)

        self.gridLayout.addWidget(self.set_velocity_rb, 0, 0, 1, 1)

        self.set_velocity_le = QLineEdit(self.widget_18)
        self.set_velocity_le.setObjectName("set_velocity_le")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.set_velocity_le.sizePolicy().hasHeightForWidth())
        self.set_velocity_le.setSizePolicy(sizePolicy2)
        self.set_velocity_le.setMaximumSize(QSize(200, 30))
        self.set_velocity_le.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.set_velocity_le, 0, 1, 1, 1)

        self.set_frequency_rb = DrawnRadioButton(self.widget_18)
        self.set_frequency_rb.setObjectName("set_frequency_rb")
        self.set_frequency_rb.setMinimumSize(QSize(200, 0))
        self.set_frequency_rb.setCheckable(True)

        self.gridLayout.addWidget(self.set_frequency_rb, 1, 0, 1, 1)

        self.set_frequency_le = QLineEdit(self.widget_18)
        self.set_frequency_le.setObjectName("set_frequency_le")
        sizePolicy2.setHeightForWidth(self.set_frequency_le.sizePolicy().hasHeightForWidth())
        self.set_frequency_le.setSizePolicy(sizePolicy2)
        self.set_frequency_le.setMaximumSize(QSize(200, 30))
        self.set_frequency_le.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.set_frequency_le, 1, 1, 1, 1)


        self.verticalLayout_8.addWidget(self.widget_18)

        self.widget_19 = QWidget(self.widget_10)
        self.widget_19.setObjectName("widget_19")
        self.horizontalLayout_6 = QHBoxLayout(self.widget_19)
        self.horizontalLayout_6.setObjectName("horizontalLayout_6")
        self.start_tunnel_btn = QPushButton(self.widget_19)
        self.start_tunnel_btn.setObjectName("start_tunnel_btn")
        self.start_tunnel_btn.setMaximumSize(QSize(125, 40))

        self.horizontalLayout_6.addWidget(self.start_tunnel_btn)

        self.widget_16 = QWidget(self.widget_19)
        self.widget_16.setObjectName("widget_16")
        self.widget_16.setMinimumSize(QSize(0, 44))
        self.widget_16.setMaximumSize(QSize(125, 16777215))
        self.widget_16.setStyleSheet("QPushButton {\n"
"    border-radius: 5px;\n"
"    border: 1px solid #FF3636;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(230, 230, 230);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #FF2626;\n"
"}")
        self.horizontalLayout_9 = QHBoxLayout(self.widget_16)
        self.horizontalLayout_9.setObjectName("horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.stop_tunnel_btn = QPushButton(self.widget_16)
        self.stop_tunnel_btn.setObjectName("stop_tunnel_btn")
        self.stop_tunnel_btn.setEnabled(False)
        self.stop_tunnel_btn.setMaximumSize(QSize(124, 40))

        self.horizontalLayout_9.addWidget(self.stop_tunnel_btn)


        self.horizontalLayout_6.addWidget(self.widget_16)


        self.verticalLayout_8.addWidget(self.widget_19)


        self.verticalLayout.addWidget(self.widget_10)

        self.widget_33 = QWidget(self.widget)
        self.widget_33.setObjectName("widget_33")
        self.widget_33.setMaximumSize(QSize(16777215, 80))
        self.widget_33.setStyleSheet("QPushButton {\n"
"    border-radius: 5px;\n"
"    border: 1px solid #FF3636;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgb(230, 230, 230);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #FF2626;\n"
"}")
        self.widget_15 = QWidget(self.widget_33)
        self.widget_15.setObjectName("widget_15")
        self.widget_15.setGeometry(QRect(20, 20, 498, 40))
        self.horizontalLayout_7 = QHBoxLayout(self.widget_15)
        self.horizontalLayout_7.setObjectName("horizontalLayout_7")

        self.verticalLayout.addWidget(self.widget_33)


        self.verticalLayout_4.addWidget(self.widget)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", "Form", None))
        self.change_dir_btn.setText("")
        self.start_saving_btn.setText(QCoreApplication.translate("Form", "Start saving", None))
        self.stop_saving_btn.setText(QCoreApplication.translate("Form", "Stop saving", None))
        self.set_name_btn.setText(QCoreApplication.translate("Form", "Set name", None))
        self.save_timer_chb.setText("")
        self.label_7.setText(QCoreApplication.translate("Form", "Timer", None))
        self.plc_not_connected_lbl.setText(QCoreApplication.translate("Form", "Wind tunnel not connected", None))
        self.connect_tunel_btn.setText(QCoreApplication.translate("Form", "Connect tunnel", None))
        self.disconnect_tunnel_btn.setText(QCoreApplication.translate("Form", "Disconnect tunnel", None))
        self.label.setText(QCoreApplication.translate("Form", "Temp :", None))
        self.temp_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_12.setText(QCoreApplication.translate("Form", "\u00b0C", None))
        self.label_2.setText(QCoreApplication.translate("Form", "A. pressure:", None))
        self.atm_pressure_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_4.setText(QCoreApplication.translate("Form", "hPa", None))
        self.label_5.setText(QCoreApplication.translate("Form", "Humidity:", None))
        self.humidity_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_9.setText(QCoreApplication.translate("Form", "%", None))
        self.label_3.setText(QCoreApplication.translate("Form", "Velocity (m/s):", None))
        self.label_13.setText(QCoreApplication.translate("Form", "Temperature (\u00b0C):", None))
        self.label_6.setText(QCoreApplication.translate("Form", "Average:", None))
        self.wind_velocity_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_14.setText(QCoreApplication.translate("Form", "Average:", None))
        self.average_temp_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_22.setText(QCoreApplication.translate("Form", "Fan frequency (Hz):", None))
        self.label_8.setText(QCoreApplication.translate("Form", "Pressure (Pa):", None))
        self.label_23.setText(QCoreApplication.translate("Form", "Average:", None))
        self.frequency_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_10.setText(QCoreApplication.translate("Form", "Average:", None))
        self.pressure_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.set_velocity_rb.setText(QCoreApplication.translate("Form", "Imposed velocity (m/s):", None))
        self.set_velocity_le.setPlaceholderText(QCoreApplication.translate("Form", "0-50", None))
        self.set_frequency_rb.setText(QCoreApplication.translate("Form", "Imposed frequency (Hz):", None))
        self.set_frequency_le.setInputMask("")
        self.set_frequency_le.setText("")
        self.set_frequency_le.setPlaceholderText(QCoreApplication.translate("Form", "0-50", None))
        self.start_tunnel_btn.setText(QCoreApplication.translate("Form", "Start", None))
        self.stop_tunnel_btn.setText(QCoreApplication.translate("Form", "Stop", None))
    # retranslateUi

