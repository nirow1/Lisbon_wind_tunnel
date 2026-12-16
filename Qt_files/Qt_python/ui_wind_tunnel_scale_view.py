
################################################################################
## Form generated from reading UI file 'wind_tunnel_scale_viewUWmXeO.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import QCoreApplication, QMetaObject, QSize, Qt
from PySide6.QtWidgets import (
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QSizePolicy,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from Gui.Custom_widgets.toggle import AnimatedToggle


class Ui_Form:
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName("Form")
        Form.resize(1215, 788)
        Form.setMaximumSize(QSize(16777215, 16777215))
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
"#widget_11, #widget_31, #widget_40, #widget_9, #widget_22, #widget_15, #widget_12, #temp_engine_lbl, #max_min_temp_lbl,#max_min_pressure_lbl, #pressure_lbl, #wind_velocity_lbl, #max_min_velocity_lbl,\n"
"#frequency_lbl{\n"
"	border: 1px solid #ccc;\n"
"}")
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName("verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.widget_13 = QWidget(Form)
        self.widget_13.setObjectName("widget_13")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.widget_13.sizePolicy().hasHeightForWidth())
        self.widget_13.setSizePolicy(sizePolicy)
        self.verticalLayout_6 = QVBoxLayout(self.widget_13)
        self.verticalLayout_6.setObjectName("verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(1, -1, 1, 1)
        self.connected_message_wg = QWidget(self.widget_13)
        self.connected_message_wg.setObjectName("connected_message_wg")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.connected_message_wg.sizePolicy().hasHeightForWidth())
        self.connected_message_wg.setSizePolicy(sizePolicy1)
        self.connected_message_wg.setMinimumSize(QSize(0, 0))
        self.connected_message_wg.setStyleSheet("QLabel {\n"
"    background-color: #FF3636;\n"
"    border-radius: 7px;\n"
"    color: white; /* Optional: makes the text readable on red */\n"
"}\n"
"")
        self.horizontalLayout_7 = QHBoxLayout(self.connected_message_wg)
        self.horizontalLayout_7.setSpacing(3)
        self.horizontalLayout_7.setObjectName("horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.lbl = QLabel(self.connected_message_wg)
        self.lbl.setObjectName("lbl")
        self.lbl.setMinimumSize(QSize(0, 25))
        self.lbl.setMaximumSize(QSize(250, 25))
        self.lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_7.addWidget(self.lbl)


        self.verticalLayout_6.addWidget(self.connected_message_wg)

        self.widget = QWidget(self.widget_13)
        self.widget.setObjectName("widget")
        self.widget.setMinimumSize(QSize(0, 40))
        self.widget.setMaximumSize(QSize(16777215, 40))
        self.horizontalLayout = QHBoxLayout(self.widget)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.chart_pg_btn = QPushButton(self.widget)
        self.chart_pg_btn.setObjectName("chart_pg_btn")
        self.chart_pg_btn.setMaximumSize(QSize(100, 35))

        self.horizontalLayout.addWidget(self.chart_pg_btn)

        self.test_plan_pg_btn = QPushButton(self.widget)
        self.test_plan_pg_btn.setObjectName("test_plan_pg_btn")
        self.test_plan_pg_btn.setMaximumSize(QSize(100, 35))

        self.horizontalLayout.addWidget(self.test_plan_pg_btn)


        self.verticalLayout_6.addWidget(self.widget)

        self.stackedWidget = QStackedWidget(self.widget_13)
        self.stackedWidget.setObjectName("stackedWidget")
        self.chart_pg = QWidget()
        self.chart_pg.setObjectName("chart_pg")
        self.verticalLayout_2 = QVBoxLayout(self.chart_pg)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.widget_45 = QWidget(self.chart_pg)
        self.widget_45.setObjectName("widget_45")
        self.widget_45.setMinimumSize(QSize(0, 35))
        self.widget_45.setMaximumSize(QSize(16777215, 35))
        self.horizontalLayout_21 = QHBoxLayout(self.widget_45)
        self.horizontalLayout_21.setObjectName("horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(1, 1, 1, 1)
        self.label_16 = QLabel(self.widget_45)
        self.label_16.setObjectName("label_16")
        self.label_16.setMaximumSize(QSize(200, 16777215))
        self.label_16.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_21.addWidget(self.label_16)

        self.fx_lbl = QLabel(self.widget_45)
        self.fx_lbl.setObjectName("fx_lbl")
        self.fx_lbl.setMinimumSize(QSize(0, 0))
        self.fx_lbl.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_21.addWidget(self.fx_lbl)

        self.label_18 = QLabel(self.widget_45)
        self.label_18.setObjectName("label_18")
        self.label_18.setMaximumSize(QSize(200, 16777215))
        self.label_18.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_21.addWidget(self.label_18)

        self.fy_lbl = QLabel(self.widget_45)
        self.fy_lbl.setObjectName("fy_lbl")
        self.fy_lbl.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_21.addWidget(self.fy_lbl)

        self.label_2 = QLabel(self.widget_45)
        self.label_2.setObjectName("label_2")
        self.label_2.setMaximumSize(QSize(200, 16777215))
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_21.addWidget(self.label_2)

        self.fz_lbl = QLabel(self.widget_45)
        self.fz_lbl.setObjectName("fz_lbl")
        self.fz_lbl.setMinimumSize(QSize(0, 0))
        self.fz_lbl.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_21.addWidget(self.fz_lbl)

        self.label_15 = QLabel(self.widget_45)
        self.label_15.setObjectName("label_15")
        self.label_15.setMaximumSize(QSize(200, 16777215))
        self.label_15.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_21.addWidget(self.label_15)

        self.mx_lbl = QLabel(self.widget_45)
        self.mx_lbl.setObjectName("mx_lbl")
        self.mx_lbl.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_21.addWidget(self.mx_lbl)

        self.label_20 = QLabel(self.widget_45)
        self.label_20.setObjectName("label_20")
        self.label_20.setMaximumSize(QSize(200, 16777215))
        self.label_20.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_21.addWidget(self.label_20)

        self.my_lbl = QLabel(self.widget_45)
        self.my_lbl.setObjectName("my_lbl")
        self.my_lbl.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_21.addWidget(self.my_lbl)

        self.label_22 = QLabel(self.widget_45)
        self.label_22.setObjectName("label_22")
        self.label_22.setMaximumSize(QSize(200, 16777215))
        self.label_22.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_21.addWidget(self.label_22)

        self.mz_lbl = QLabel(self.widget_45)
        self.mz_lbl.setObjectName("mz_lbl")
        self.mz_lbl.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_21.addWidget(self.mz_lbl)


        self.verticalLayout_2.addWidget(self.widget_45)

        self.widget_38 = QWidget(self.chart_pg)
        self.widget_38.setObjectName("widget_38")
        self.scale_chart = QGridLayout(self.widget_38)
        self.scale_chart.setObjectName("scale_chart")
        self.scale_chart.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout_2.addWidget(self.widget_38)

        self.widget_50 = QWidget(self.chart_pg)
        self.widget_50.setObjectName("widget_50")
        self.widget_50.setMinimumSize(QSize(0, 35))
        self.widget_50.setMaximumSize(QSize(16777215, 35))
        self.horizontalLayout_26 = QHBoxLayout(self.widget_50)
        self.horizontalLayout_26.setObjectName("horizontalLayout_26")
        self.horizontalLayout_26.setContentsMargins(1, 1, 1, 1)
        self.widget_16 = QWidget(self.widget_50)
        self.widget_16.setObjectName("widget_16")
        self.widget_16.setMinimumSize(QSize(0, 0))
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
        self.stop_scale_btn = QPushButton(self.widget_16)
        self.stop_scale_btn.setObjectName("stop_scale_btn")
        self.stop_scale_btn.setEnabled(False)
        self.stop_scale_btn.setMaximumSize(QSize(100, 30))

        self.horizontalLayout_9.addWidget(self.stop_scale_btn)


        self.horizontalLayout_26.addWidget(self.widget_16)

        self.tare_btn = QPushButton(self.widget_50)
        self.tare_btn.setObjectName("tare_btn")
        self.tare_btn.setMaximumSize(QSize(100, 30))

        self.horizontalLayout_26.addWidget(self.tare_btn)


        self.verticalLayout_2.addWidget(self.widget_50)

        self.widget_24 = QWidget(self.chart_pg)
        self.widget_24.setObjectName("widget_24")
        self.widget_24.setMinimumSize(QSize(0, 35))
        self.widget_24.setMaximumSize(QSize(16777215, 35))
        self.horizontalLayout_17 = QHBoxLayout(self.widget_24)
        self.horizontalLayout_17.setObjectName("horizontalLayout_17")
        self.horizontalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.widget_44 = QWidget(self.widget_24)
        self.widget_44.setObjectName("widget_44")
        self.widget_44.setMaximumSize(QSize(300, 16777215))
        self.horizontalLayout_20 = QHBoxLayout(self.widget_44)
        self.horizontalLayout_20.setObjectName("horizontalLayout_20")
        self.horizontalLayout_20.setContentsMargins(1, 1, 1, 1)
        self.label_14 = QLabel(self.widget_44)
        self.label_14.setObjectName("label_14")
        self.label_14.setMaximumSize(QSize(50, 16777215))
        self.label_14.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_20.addWidget(self.label_14)

        self.set_pitch_le = QLineEdit(self.widget_44)
        self.set_pitch_le.setObjectName("set_pitch_le")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.set_pitch_le.sizePolicy().hasHeightForWidth())
        self.set_pitch_le.setSizePolicy(sizePolicy2)
        self.set_pitch_le.setMinimumSize(QSize(0, 0))
        self.set_pitch_le.setMaximumSize(QSize(60, 30))

        self.horizontalLayout_20.addWidget(self.set_pitch_le)

        self.widget_53 = QWidget(self.widget_44)
        self.widget_53.setObjectName("widget_53")
        self.widget_53.setMaximumSize(QSize(200, 16777215))
        self.horizontalLayout_29 = QHBoxLayout(self.widget_53)
        self.horizontalLayout_29.setObjectName("horizontalLayout_29")
        self.horizontalLayout_29.setContentsMargins(1, 1, 1, 1)
        self.set_pitch_btn = QPushButton(self.widget_53)
        self.set_pitch_btn.setObjectName("set_pitch_btn")
        self.set_pitch_btn.setMinimumSize(QSize(0, 0))
        self.set_pitch_btn.setMaximumSize(QSize(55, 30))

        self.horizontalLayout_29.addWidget(self.set_pitch_btn)

        self.label_24 = QLabel(self.widget_53)
        self.label_24.setObjectName("label_24")
        self.label_24.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_29.addWidget(self.label_24)

        self.current_pitch_lbl = QLabel(self.widget_53)
        self.current_pitch_lbl.setObjectName("current_pitch_lbl")

        self.horizontalLayout_29.addWidget(self.current_pitch_lbl)


        self.horizontalLayout_20.addWidget(self.widget_53)


        self.horizontalLayout_17.addWidget(self.widget_44)

        self.widget_51 = QWidget(self.widget_24)
        self.widget_51.setObjectName("widget_51")
        self.widget_51.setMaximumSize(QSize(300, 16777215))
        self.horizontalLayout_27 = QHBoxLayout(self.widget_51)
        self.horizontalLayout_27.setObjectName("horizontalLayout_27")
        self.horizontalLayout_27.setContentsMargins(1, 1, 1, 1)
        self.label_21 = QLabel(self.widget_51)
        self.label_21.setObjectName("label_21")
        self.label_21.setMaximumSize(QSize(50, 16777215))
        self.label_21.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_27.addWidget(self.label_21)

        self.set_roll_le = QLineEdit(self.widget_51)
        self.set_roll_le.setObjectName("set_roll_le")
        sizePolicy2.setHeightForWidth(self.set_roll_le.sizePolicy().hasHeightForWidth())
        self.set_roll_le.setSizePolicy(sizePolicy2)
        self.set_roll_le.setMinimumSize(QSize(0, 0))
        self.set_roll_le.setMaximumSize(QSize(60, 30))

        self.horizontalLayout_27.addWidget(self.set_roll_le)

        self.widget_54 = QWidget(self.widget_51)
        self.widget_54.setObjectName("widget_54")
        self.widget_54.setMaximumSize(QSize(200, 16777215))
        self.horizontalLayout_30 = QHBoxLayout(self.widget_54)
        self.horizontalLayout_30.setObjectName("horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(0, 0, 0, 0)
        self.set_roll_btn = QPushButton(self.widget_54)
        self.set_roll_btn.setObjectName("set_roll_btn")
        self.set_roll_btn.setMinimumSize(QSize(0, 0))
        self.set_roll_btn.setMaximumSize(QSize(55, 30))

        self.horizontalLayout_30.addWidget(self.set_roll_btn)

        self.label_26 = QLabel(self.widget_54)
        self.label_26.setObjectName("label_26")
        self.label_26.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_30.addWidget(self.label_26)

        self.current_roll_lbl = QLabel(self.widget_54)
        self.current_roll_lbl.setObjectName("current_roll_lbl")

        self.horizontalLayout_30.addWidget(self.current_roll_lbl)


        self.horizontalLayout_27.addWidget(self.widget_54)


        self.horizontalLayout_17.addWidget(self.widget_51)

        self.widget_52 = QWidget(self.widget_24)
        self.widget_52.setObjectName("widget_52")
        self.widget_52.setMaximumSize(QSize(300, 16777215))
        self.horizontalLayout_28 = QHBoxLayout(self.widget_52)
        self.horizontalLayout_28.setObjectName("horizontalLayout_28")
        self.horizontalLayout_28.setContentsMargins(1, 1, 1, 1)
        self.label_23 = QLabel(self.widget_52)
        self.label_23.setObjectName("label_23")
        self.label_23.setMaximumSize(QSize(50, 16777215))
        self.label_23.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_28.addWidget(self.label_23)

        self.set_yaw_le = QLineEdit(self.widget_52)
        self.set_yaw_le.setObjectName("set_yaw_le")
        sizePolicy2.setHeightForWidth(self.set_yaw_le.sizePolicy().hasHeightForWidth())
        self.set_yaw_le.setSizePolicy(sizePolicy2)
        self.set_yaw_le.setMinimumSize(QSize(0, 0))
        self.set_yaw_le.setMaximumSize(QSize(60, 30))

        self.horizontalLayout_28.addWidget(self.set_yaw_le)

        self.widget_55 = QWidget(self.widget_52)
        self.widget_55.setObjectName("widget_55")
        self.widget_55.setMaximumSize(QSize(200, 16777215))
        self.horizontalLayout_31 = QHBoxLayout(self.widget_55)
        self.horizontalLayout_31.setObjectName("horizontalLayout_31")
        self.horizontalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.set_yaw_btn = QPushButton(self.widget_55)
        self.set_yaw_btn.setObjectName("set_yaw_btn")
        self.set_yaw_btn.setMinimumSize(QSize(0, 0))
        self.set_yaw_btn.setMaximumSize(QSize(55, 30))

        self.horizontalLayout_31.addWidget(self.set_yaw_btn)

        self.label_28 = QLabel(self.widget_55)
        self.label_28.setObjectName("label_28")
        self.label_28.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_31.addWidget(self.label_28)

        self.current_yaw_lbl = QLabel(self.widget_55)
        self.current_yaw_lbl.setObjectName("current_yaw_lbl")

        self.horizontalLayout_31.addWidget(self.current_yaw_lbl)


        self.horizontalLayout_28.addWidget(self.widget_55)


        self.horizontalLayout_17.addWidget(self.widget_52)


        self.verticalLayout_2.addWidget(self.widget_24)

        self.widget_2 = QWidget(self.chart_pg)
        self.widget_2.setObjectName("widget_2")
        self.widget_2.setMaximumSize(QSize(16777215, 40))
        self.horizontalLayout_2 = QHBoxLayout(self.widget_2)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.widget_3 = QWidget(self.widget_2)
        self.widget_3.setObjectName("widget_3")
        self.widget_3.setMaximumSize(QSize(500, 16777215))
        self.horizontalLayout_3 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(1, 1, 1, 1)
        self.label_10 = QLabel(self.widget_3)
        self.label_10.setObjectName("label_10")
        self.label_10.setMaximumSize(QSize(45, 16777215))
        self.label_10.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.horizontalLayout_3.addWidget(self.label_10)

        self.label_4 = QLabel(self.widget_3)
        self.label_4.setObjectName("label_4")
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.label_4)

        self.pitch_altitude_le = QLineEdit(self.widget_3)
        self.pitch_altitude_le.setObjectName("pitch_altitude_le")
        sizePolicy2.setHeightForWidth(self.pitch_altitude_le.sizePolicy().hasHeightForWidth())
        self.pitch_altitude_le.setSizePolicy(sizePolicy2)
        self.pitch_altitude_le.setMinimumSize(QSize(0, 30))
        self.pitch_altitude_le.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout_3.addWidget(self.pitch_altitude_le)

        self.label_29 = QLabel(self.widget_3)
        self.label_29.setObjectName("label_29")

        self.horizontalLayout_3.addWidget(self.label_29)

        self.pitch_offset_le = QLineEdit(self.widget_3)
        self.pitch_offset_le.setObjectName("pitch_offset_le")
        sizePolicy2.setHeightForWidth(self.pitch_offset_le.sizePolicy().hasHeightForWidth())
        self.pitch_offset_le.setSizePolicy(sizePolicy2)
        self.pitch_offset_le.setMaximumSize(QSize(50, 30))

        self.horizontalLayout_3.addWidget(self.pitch_offset_le)

        self.label_5 = QLabel(self.widget_3)
        self.label_5.setObjectName("label_5")
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.label_5)

        self.pitch_frequency_le = QLineEdit(self.widget_3)
        self.pitch_frequency_le.setObjectName("pitch_frequency_le")
        sizePolicy2.setHeightForWidth(self.pitch_frequency_le.sizePolicy().hasHeightForWidth())
        self.pitch_frequency_le.setSizePolicy(sizePolicy2)
        self.pitch_frequency_le.setMinimumSize(QSize(0, 30))
        self.pitch_frequency_le.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout_3.addWidget(self.pitch_frequency_le)

        self.label = QLabel(self.widget_3)
        self.label.setObjectName("label")
        self.label.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.label)

        self.pitch_chb = AnimatedToggle(self.widget_3)
        self.pitch_chb.setObjectName("pitch_chb")
        self.pitch_chb.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_3.addWidget(self.pitch_chb)

        self.label_3 = QLabel(self.widget_3)
        self.label_3.setObjectName("label_3")

        self.horizontalLayout_3.addWidget(self.label_3)


        self.horizontalLayout_2.addWidget(self.widget_3)

        self.widget_6 = QWidget(self.widget_2)
        self.widget_6.setObjectName("widget_6")
        self.widget_6.setMaximumSize(QSize(500, 16777215))
        self.horizontalLayout_5 = QHBoxLayout(self.widget_6)
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(1, 1, 1, 1)
        self.label_12 = QLabel(self.widget_6)
        self.label_12.setObjectName("label_12")
        self.label_12.setMaximumSize(QSize(45, 16777215))
        self.label_12.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.horizontalLayout_5.addWidget(self.label_12)

        self.label_13 = QLabel(self.widget_6)
        self.label_13.setObjectName("label_13")
        self.label_13.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.label_13)

        self.roll_altitude_le = QLineEdit(self.widget_6)
        self.roll_altitude_le.setObjectName("roll_altitude_le")
        sizePolicy2.setHeightForWidth(self.roll_altitude_le.sizePolicy().hasHeightForWidth())
        self.roll_altitude_le.setSizePolicy(sizePolicy2)
        self.roll_altitude_le.setMinimumSize(QSize(0, 30))
        self.roll_altitude_le.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_5.addWidget(self.roll_altitude_le)

        self.label_27 = QLabel(self.widget_6)
        self.label_27.setObjectName("label_27")

        self.horizontalLayout_5.addWidget(self.label_27)

        self.roll_offset_le = QLineEdit(self.widget_6)
        self.roll_offset_le.setObjectName("roll_offset_le")
        self.roll_offset_le.setMaximumSize(QSize(50, 30))

        self.horizontalLayout_5.addWidget(self.roll_offset_le)

        self.label_17 = QLabel(self.widget_6)
        self.label_17.setObjectName("label_17")
        self.label_17.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.label_17)

        self.roll_frequency_le = QLineEdit(self.widget_6)
        self.roll_frequency_le.setObjectName("roll_frequency_le")
        sizePolicy2.setHeightForWidth(self.roll_frequency_le.sizePolicy().hasHeightForWidth())
        self.roll_frequency_le.setSizePolicy(sizePolicy2)
        self.roll_frequency_le.setMinimumSize(QSize(0, 30))
        self.roll_frequency_le.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_5.addWidget(self.roll_frequency_le)

        self.label_19 = QLabel(self.widget_6)
        self.label_19.setObjectName("label_19")
        self.label_19.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.label_19)

        self.roll_chb = AnimatedToggle(self.widget_6)
        self.roll_chb.setObjectName("roll_chb")
        self.roll_chb.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_5.addWidget(self.roll_chb)

        self.label_25 = QLabel(self.widget_6)
        self.label_25.setObjectName("label_25")

        self.horizontalLayout_5.addWidget(self.label_25)


        self.horizontalLayout_2.addWidget(self.widget_6)

        self.widget_4 = QWidget(self.widget_2)
        self.widget_4.setObjectName("widget_4")
        self.widget_4.setMaximumSize(QSize(500, 16777215))
        self.horizontalLayout_4 = QHBoxLayout(self.widget_4)
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(1, 1, 1, 1)
        self.label_11 = QLabel(self.widget_4)
        self.label_11.setObjectName("label_11")
        self.label_11.setMaximumSize(QSize(45, 16777215))
        self.label_11.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.horizontalLayout_4.addWidget(self.label_11)

        self.label_8 = QLabel(self.widget_4)
        self.label_8.setObjectName("label_8")
        self.label_8.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_8)

        self.yaw_altitude_le = QLineEdit(self.widget_4)
        self.yaw_altitude_le.setObjectName("yaw_altitude_le")
        sizePolicy2.setHeightForWidth(self.yaw_altitude_le.sizePolicy().hasHeightForWidth())
        self.yaw_altitude_le.setSizePolicy(sizePolicy2)
        self.yaw_altitude_le.setMaximumSize(QSize(60, 30))

        self.horizontalLayout_4.addWidget(self.yaw_altitude_le)

        self.label_30 = QLabel(self.widget_4)
        self.label_30.setObjectName("label_30")

        self.horizontalLayout_4.addWidget(self.label_30)

        self.yaw_offset_le = QLineEdit(self.widget_4)
        self.yaw_offset_le.setObjectName("yaw_offset_le")
        self.yaw_offset_le.setMaximumSize(QSize(50, 30))

        self.horizontalLayout_4.addWidget(self.yaw_offset_le)

        self.label_9 = QLabel(self.widget_4)
        self.label_9.setObjectName("label_9")
        self.label_9.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_9)

        self.yaw_frequency_le = QLineEdit(self.widget_4)
        self.yaw_frequency_le.setObjectName("yaw_frequency_le")
        sizePolicy2.setHeightForWidth(self.yaw_frequency_le.sizePolicy().hasHeightForWidth())
        self.yaw_frequency_le.setSizePolicy(sizePolicy2)
        self.yaw_frequency_le.setMaximumSize(QSize(60, 30))

        self.horizontalLayout_4.addWidget(self.yaw_frequency_le)

        self.label_7 = QLabel(self.widget_4)
        self.label_7.setObjectName("label_7")
        self.label_7.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_7)

        self.yaw_chb = AnimatedToggle(self.widget_4)
        self.yaw_chb.setObjectName("yaw_chb")
        self.yaw_chb.setMaximumSize(QSize(60, 16777215))

        self.horizontalLayout_4.addWidget(self.yaw_chb)

        self.label_6 = QLabel(self.widget_4)
        self.label_6.setObjectName("label_6")

        self.horizontalLayout_4.addWidget(self.label_6)


        self.horizontalLayout_2.addWidget(self.widget_4)


        self.verticalLayout_2.addWidget(self.widget_2)

        self.stackedWidget.addWidget(self.chart_pg)
        self.test_plan_pg = QWidget()
        self.test_plan_pg.setObjectName("test_plan_pg")
        self.verticalLayout_4 = QVBoxLayout(self.test_plan_pg)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.widget_205 = QWidget(self.test_plan_pg)
        self.widget_205.setObjectName("widget_205")
        self.test_plan_lo = QVBoxLayout(self.widget_205)
        self.test_plan_lo.setObjectName("test_plan_lo")
        self.test_plan_lo.setContentsMargins(0, 0, 0, 0)

        self.verticalLayout_4.addWidget(self.widget_205)

        self.stackedWidget.addWidget(self.test_plan_pg)

        self.verticalLayout_6.addWidget(self.stackedWidget)


        self.verticalLayout.addWidget(self.widget_13)


        self.retranslateUi(Form)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", "Form", None))
        self.lbl.setText(QCoreApplication.translate("Form", "Scales not connected", None))
        self.chart_pg_btn.setText(QCoreApplication.translate("Form", "Chart", None))
        self.test_plan_pg_btn.setText(QCoreApplication.translate("Form", "Test plan", None))
        self.label_16.setText(QCoreApplication.translate("Form", "Fx:", None))
        self.fx_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_18.setText(QCoreApplication.translate("Form", "Fy:", None))
        self.fy_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_2.setText(QCoreApplication.translate("Form", "Fz:", None))
        self.fz_lbl.setText(QCoreApplication.translate("Form", "00.0", None))
        self.label_15.setText(QCoreApplication.translate("Form", "Mx:", None))
        self.mx_lbl.setText(QCoreApplication.translate("Form", "00.0", None))
        self.label_20.setText(QCoreApplication.translate("Form", "My:", None))
        self.my_lbl.setText(QCoreApplication.translate("Form", "00.0", None))
        self.label_22.setText(QCoreApplication.translate("Form", "Mz:", None))
        self.mz_lbl.setText(QCoreApplication.translate("Form", "00.0", None))
        self.stop_scale_btn.setText(QCoreApplication.translate("Form", "Stop", None))
        self.tare_btn.setText(QCoreApplication.translate("Form", "Tare", None))
        self.label_14.setText(QCoreApplication.translate("Form", "Pitch:", None))
        self.set_pitch_btn.setText(QCoreApplication.translate("Form", "Set", None))
        self.label_24.setText(QCoreApplication.translate("Form", "Cur.:", None))
        self.current_pitch_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_21.setText(QCoreApplication.translate("Form", "Roll:", None))
        self.set_roll_btn.setText(QCoreApplication.translate("Form", "Set", None))
        self.label_26.setText(QCoreApplication.translate("Form", "Cur.:", None))
        self.current_roll_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_23.setText(QCoreApplication.translate("Form", "Yaw:", None))
        self.set_yaw_btn.setText(QCoreApplication.translate("Form", "Set", None))
        self.label_28.setText(QCoreApplication.translate("Form", "Cur.:", None))
        self.current_yaw_lbl.setText(QCoreApplication.translate("Form", "0.00", None))
        self.label_10.setText(QCoreApplication.translate("Form", "Pitch", None))
        self.label_4.setText(QCoreApplication.translate("Form", "Amp.:", None))
        self.pitch_altitude_le.setPlaceholderText(QCoreApplication.translate("Form", "\u00b0", None))
        self.label_29.setText(QCoreApplication.translate("Form", "off.:", None))
        self.pitch_offset_le.setPlaceholderText(QCoreApplication.translate("Form", "\u00b0", None))
        self.label_5.setText(QCoreApplication.translate("Form", "Freq.:", None))
        self.pitch_frequency_le.setPlaceholderText(QCoreApplication.translate("Form", "Hz", None))
        self.label.setText(QCoreApplication.translate("Form", "Off", None))
        self.pitch_chb.setText("")
        self.label_3.setText(QCoreApplication.translate("Form", "On", None))
        self.label_12.setText(QCoreApplication.translate("Form", "Roll", None))
        self.label_13.setText(QCoreApplication.translate("Form", "Amp.:", None))
        self.roll_altitude_le.setPlaceholderText(QCoreApplication.translate("Form", "\u00b0", None))
        self.label_27.setText(QCoreApplication.translate("Form", "Off.:", None))
        self.roll_offset_le.setPlaceholderText(QCoreApplication.translate("Form", "\u00b0", None))
        self.label_17.setText(QCoreApplication.translate("Form", "Freq.:", None))
        self.roll_frequency_le.setPlaceholderText(QCoreApplication.translate("Form", "Hz", None))
        self.label_19.setText(QCoreApplication.translate("Form", "Off", None))
        self.roll_chb.setText("")
        self.label_25.setText(QCoreApplication.translate("Form", "On", None))
        self.label_11.setText(QCoreApplication.translate("Form", "Yaw", None))
        self.label_8.setText(QCoreApplication.translate("Form", "Amp.:", None))
        self.yaw_altitude_le.setText("")
        self.yaw_altitude_le.setPlaceholderText(QCoreApplication.translate("Form", "\u00b0", None))
        self.label_30.setText(QCoreApplication.translate("Form", "Off.:", None))
        self.yaw_offset_le.setText("")
        self.yaw_offset_le.setPlaceholderText(QCoreApplication.translate("Form", "\u00b0", None))
        self.label_9.setText(QCoreApplication.translate("Form", "Freq.:", None))
        self.yaw_frequency_le.setPlaceholderText(QCoreApplication.translate("Form", "Hz", None))
        self.label_7.setText(QCoreApplication.translate("Form", "Off", None))
        self.yaw_chb.setText("")
        self.label_6.setText(QCoreApplication.translate("Form", "On", None))
    # retranslateUi

