from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QColor, QPainter, QPalette, QPen
from PySide6.QtWidgets import QRadioButton, QStyle, QStyleOptionButton


class DrawnRadioButton(QRadioButton):
    """Radio button that paints its own indicator.

    The Windows 11 Qt style leaves the circle of a disabled ``QRadioButton``
    blank. This subclass draws the indicator in every state, including
    disabled, and lets the current style draw the label.

    Promote a Designer ``QRadioButton`` to this class with header
    ``Gui/Custom_widgets/radio_button`` (global include). Designer passes
    only the parent widget, which this constructor accepts.
    """

    _GREEN = QColor("#4CAF50")
    # #4CAF50 mixed halfway with gray so a disabled selection stays visible.
    _GREEN_MUTED = QColor("#8ABB8C")
    _LIGHT_RING = QColor(0x5C, 0x5C, 0x5C)
    _LIGHT_RING_DISABLED = QColor(0x80, 0x80, 0x80)
    _DARK_RING = QColor(0xD0, 0xD0, 0xD0)
    _DARK_RING_DISABLED = QColor(0x9A, 0x9A, 0x9A)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover, True)

    def paintEvent(self, _event):
        option = QStyleOptionButton()
        self.initStyleOption(option)

        painter = QPainter(self)
        try:
            label = QStyleOptionButton(option)
            label.rect = self.style().subElementRect(
                QStyle.SubElement.SE_RadioButtonContents, option, self
            )
            self.style().drawControl(
                QStyle.ControlElement.CE_RadioButtonLabel, label, painter, self
            )
            painter.setClipping(False)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
            self._draw_indicator(painter, option)
        finally:
            painter.end()

    def _draw_indicator(self, painter, option):
        rect = self.style().subElementRect(
            QStyle.SubElement.SE_RadioButtonIndicator, option, self
        )
        side = min(rect.width(), rect.height())
        if side < 4:
            return

        bounds = QRectF(0, 0, side, side)
        bounds.moveCenter(QRectF(rect).center())

        enabled = self.isEnabled()
        checked = self.isChecked()
        hover = enabled and bool(option.state & QStyle.StateFlag.State_MouseOver)
        sunken = enabled and bool(option.state & QStyle.StateFlag.State_Sunken)

        fill = self.palette().color(QPalette.ColorRole.Base)
        light_background = fill.lightness() >= 128
        if enabled:
            neutral = self._LIGHT_RING if light_background else self._DARK_RING
        else:
            neutral = self._LIGHT_RING_DISABLED if light_background else self._DARK_RING_DISABLED

        if checked or ((hover or sunken) and enabled):
            mark = self._GREEN if enabled else self._GREEN_MUTED
        else:
            mark = neutral
        ring = mark
        dot = mark

        pen_width = max(1.35, side / 11.0)
        inset = pen_width / 2.0
        circle = bounds.adjusted(inset, inset, -inset, -inset)
        if circle.width() <= 1 or circle.height() <= 1:
            return

        painter.setPen(QPen(ring, pen_width))
        painter.setBrush(fill)
        painter.drawEllipse(circle)

        if not checked:
            return

        dot_scale = 0.40 if sunken else 0.50
        dot_side = circle.width() * dot_scale
        dot_rect = QRectF(0, 0, dot_side, dot_side)
        dot_rect.moveCenter(circle.center())
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(dot)
        painter.drawEllipse(dot_rect)
