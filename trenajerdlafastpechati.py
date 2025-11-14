import sys
from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, QLineEdit, QVBoxLayout, QWidget,
    QPushButton, QLabel, QHBoxLayout, QStackedWidget
)
import random
from PyQt6.QtGui import QFont


# блокирует Backspace, Delite

class NoBackSpaceLineEdit(QLineEdit):
    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Backspace, Qt.Key.Key_Delete):
            return
        else:
            super().keyPressEvent(event)


class FastPrintingSimulator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.elapsed_time = 0
        self.test_in_progress = False
        self.current_target_text = ""
        self.chars_typed = 0
        self.correct_chars = 0
        self.no_correct_chars = 0
        self.wpm = 0
        self.accuracy_rate = 0.0
        self.current_mode = None
        self.escc = True
        self.enterr = True

        self.setGeometry(1300, 300, 1000, 400)
        self.setWindowTitle('Тренажер для быстрой печати')

        # ...

        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)

        self.index_0 = QWidget()
        self.index_1 = QWidget()
        self.index_2 = QWidget()
        self.index_3 = QWidget()

        self.stacked_widget.addWidget(self.index_0)
        self.stacked_widget.addWidget(self.index_1)
        self.stacked_widget.addWidget(self.index_2)
        self.stacked_widget.addWidget(self.index_3)

        self.stacked_widget.setCurrentIndex(0)

        self.ikran_0()
        self.ikran_1()
        self.ikran_2()
        self.ikran_3()

        self.qt_timer_object = QTimer(self)
        self.qt_timer_object.timeout.connect(self.timer_update)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #d8dfe8;
            }
            QPushButton {
                background-color: #a3bcdc;
                color: white;
                border-radius: 10px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #213856;
            }
            QTextEdit, QLineEdit {
                background-color: #ffffff;
                border: 2px solid #ddd;
                border-radius: 5px;
                padding: 5px;
            }
            QLabel {
                font-size: 16px;
            }
        """)

    def ikran_0(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        level_buttons_layout1 = QHBoxLayout()
        level_buttons_layout2 = QHBoxLayout()
        level_buttons_layout3 = QHBoxLayout()

        font = QFont("Arial", 16, QFont.Weight.Bold)
        font1 = QFont("Arial", 12, QFont.Weight.Bold)

        self.df_jk = QPushButton('df jk')
        self.df_jk.clicked.connect(lambda: self.start_level_handler(self.df_jk_letter_for_printing()))
        self.df_jk.setFixedSize(140, 100)
        self.df_jk.setFont(font)

        self.as_l = QPushButton('as l;')
        self.as_l.clicked.connect(lambda: self.start_level_handler(self.as_l_letter_for_printing()))
        self.as_l.setFixedSize(140, 100)
        self.as_l.setFont(font)

        self.vb_nm = QPushButton('vb nm')
        self.vb_nm.clicked.connect(lambda: self.start_level_handler(self.vb_nm_letter_for_printing()))
        self.vb_nm.setFixedSize(140, 100)
        self.vb_nm.setFont(font)

        self.tg_yh = QPushButton('tg yh')
        self.tg_yh.clicked.connect(lambda: self.start_level_handler(self.tg_yh_letter_for_printing()))
        self.tg_yh.setFixedSize(140, 100)
        self.tg_yh.setFont(font)

        level_buttons_layout1.addWidget(self.df_jk)
        level_buttons_layout1.addWidget(self.as_l)
        level_buttons_layout1.addWidget(self.vb_nm)
        level_buttons_layout1.addWidget(self.tg_yh)
        main_layout.addLayout(level_buttons_layout1)

        self.er_ui = QPushButton('er ui')
        self.er_ui.clicked.connect(lambda: self.start_level_handler(self.er_ui_letter_for_printing()))
        self.er_ui.setFixedSize(140, 100)
        self.er_ui.setFont(font)

        self.qw_op = QPushButton('qw op')
        self.qw_op.clicked.connect(lambda: self.start_level_handler(self.qw_op_letter_for_printing()))
        self.qw_op.setFixedSize(140, 100)
        self.qw_op.setFont(font)

        self.xc = QPushButton('xc ,.')
        self.xc.clicked.connect(lambda: self.start_level_handler(self.xc_letter_for_printing()))
        self.xc.setFixedSize(140, 100)
        self.xc.setFont(font)

        self.x = QPushButton('x! ?/')
        self.x.clicked.connect(lambda: self.start_level_handler(self.x_letter_for_printing()))
        self.x.setFixedSize(140, 100)
        self.x.setFont(font)

        level_buttons_layout2.addWidget(self.er_ui)
        level_buttons_layout2.addWidget(self.qw_op)
        level_buttons_layout2.addWidget(self.xc)
        level_buttons_layout2.addWidget(self.x)
        main_layout.addLayout(level_buttons_layout2)

        self.short_text = QPushButton('короткие предложения')
        self.short_text.clicked.connect(lambda: self.start_level_handler1('short_sentences'))
        self.short_text.setFixedSize(205, 100)
        self.short_text.setFont(font1)

        self.long_text = QPushButton('длинные предложения')
        self.long_text.clicked.connect(lambda: self.start_level_handler1('long_sentences'))
        self.long_text.setFixedSize(205, 100)
        self.long_text.setFont(font1)

        level_buttons_layout3.addWidget(self.short_text)
        level_buttons_layout3.addWidget(self.long_text)
        main_layout.addLayout(level_buttons_layout3)

        self.index_0.setLayout(main_layout)

    def ikran_1(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        control_layout = QHBoxLayout()

        self.display_text_edit_1 = QTextEdit()
        self.display_text_edit_1.setReadOnly(True)
        self.display_text_edit_1.setStyleSheet('font-size: 20px; font-family: Monospace;')
        main_layout.addWidget(self.display_text_edit_1)

        self.input_line_edit_1 = NoBackSpaceLineEdit()
        self.input_line_edit_1.setDisabled(True)
        self.input_line_edit_1.setStyleSheet('font-size: 20px; font-family: Monospace;')
        self.input_line_edit_1.textChanged.connect(self.check_input)
        main_layout.addWidget(self.input_line_edit_1)

        self.st = QPushButton('Начать тест (enter)')
        self.st.clicked.connect(self.start_test_func)
        control_layout.addWidget(self.st)

        self.back_level = QPushButton('Вернуться к уровням')
        self.back_level.clicked.connect(self.back_level_func)
        control_layout.addWidget(self.back_level)

        self.repeat = QPushButton('Повторить')
        self.repeat.clicked.connect(self.repeat_test_func)
        control_layout.addWidget(self.repeat)

        self.stop = QPushButton('Пауза (esc)')
        self.stop.clicked.connect(self.stop_funs)
        control_layout.addWidget(self.stop)

        self.timer_label = QLabel('Время: 0с')
        main_layout.addWidget(self.timer_label)
        main_layout.addLayout(control_layout)
        self.index_1.setLayout(main_layout)

    def ikran_2(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        control_layout1 = QHBoxLayout()

        self.display_text_edit_2 = QTextEdit()
        self.display_text_edit_2.setReadOnly(True)
        self.display_text_edit_2.setStyleSheet('font-size: 20px; font-family: Monospace;')
        main_layout.addWidget(self.display_text_edit_2)

        self.input_line_edit_2 = NoBackSpaceLineEdit()
        self.input_line_edit_2.setDisabled(True)
        self.input_line_edit_2.setStyleSheet('font-size: 20px; font-family: Monospace;')
        self.input_line_edit_2.textChanged.connect(self.check_input)
        main_layout.addWidget(self.input_line_edit_2)

        self.st2 = QPushButton('Начать тест (enter)')
        self.st2.clicked.connect(self.start_test_func)
        control_layout1.addWidget(self.st2)

        self.back_level2 = QPushButton('Вернуться к уровням')
        self.back_level2.clicked.connect(self.back_level_func)
        control_layout1.addWidget(self.back_level2)

        self.repeat2 = QPushButton('Повторить')
        self.repeat2.clicked.connect(self.repeat_test_func)
        control_layout1.addWidget(self.repeat2)

        self.stop2 = QPushButton('Пауза (esc)')
        self.stop2.clicked.connect(self.stop_funs)
        control_layout1.addWidget(self.stop2)

        self.next_text = QPushButton('Следующее предложение')
        self.next_text.clicked.connect(self.next_func)
        control_layout1.addWidget(self.next_text)

        self.timer_label2 = QLabel('Время: 0с')
        main_layout.addWidget(self.timer_label2)
        main_layout.addLayout(control_layout1)
        self.index_2.setLayout(main_layout)

    def ikran_3(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        stats_layout = QHBoxLayout()

        self.words_in_minute_res = QLabel('Символов в минуту: 0')
        self.accuracy_res = QLabel('Точность: 100%')
        self.characters_entered_res = QLabel('Набрано символов: 0')
        self.timer_label1 = QLabel('Время: 0с')

        stats_layout.addWidget(self.timer_label1)
        stats_layout.addWidget(self.words_in_minute_res)
        stats_layout.addWidget(self.accuracy_res)
        stats_layout.addWidget(self.characters_entered_res)
        main_layout.addLayout(stats_layout)

        back_button = QPushButton("ОК")
        back_button.clicked.connect(self.back_level_func)
        main_layout.addWidget(back_button)
        self.index_3.setLayout(main_layout)

    def df_jk_letter_for_printing(self):
        return ['fdfk jjkd dfkj kfjd fjdf kfjk jdfk fjd kfj dkf jkd fjkd kfjd fjdf kfjk jdfk fjd dfkj']

    def as_l_letter_for_printing(self):
        return ['sal; alas l;as asla s;al s;la l;sa al;s s;a l;s a l;s;al;asl;a sl;as;las;als;als;als']

    def vb_nm_letter_for_printing(self):
        return ['vbmn bmvn mnvb nmbv bvnm bmnv bvn mnvb bvmn nmbv vmnb vbnm bmvm mnvb nmbv bvnm ']

    def tg_yh_letter_for_printing(self):
        return ['hgyt gthy ythg hgyt gthy ythg hgyt gthy ythg hgyt gthy ythg hgyt gthy ythg hgyt']

    def er_ui_letter_for_printing(self):
        return ['ieur ruie uire euri ireu uier eiru ieru ireu uire euri irue uieru ieur uireui erui erui']

    def qw_op_letter_for_printing(self):
        return ['poqw opqw wopq oqwp pqwo qopw opqw wopq oqwp pqwo qopw opqw wopq oqwp pqwo qopw opqw']

    def xc_letter_for_printing(self):
        return ['c.x, .x,c ,.xc .,xc x,c. x,.c c.x, .x,c ,.xc .,xc x,c. x,.c c.x, .x,c ,.xc .,xc']

    def x_letter_for_printing(self):
        return ['?z!/ /?z! !/?z z!/? ?z!/ /?z! !/?z z!/? ?z!/ /?z! !/?z z!/? ?z!/ /?z! !/?z z!/? ?z!/']

    def short_sentences_for_printing(self):
        return [
            'It always seems impossible until it is done. - Nelson Mandela',
            'Stay hungry, stay foolish. - Steve Jobs',
            'Time flies quickly.", "Practice makes perfect.',
            'The quick brown fox jumps.", "Learning is a treasure.'
        ]

    def long_sentences_for_printing(self):
        return [
            'The process of learning to type faster is primarily one of consistency and technique.'
            'Focus on striking the correct keys with minimal hand movement, and use all ten fingers effectively.',
            'The history of computing is a fascinating journey that began with mechanical devices'
            'and evolved into the sophisticated digital world we inhabit today.',
            'Always do your best to keep your eyes on the screen, using your fingers memory to find the required keys.'
        ]

    # методы подготавливают экран с текстом и полядля ввода.

    def start_level_handler(self, text_in_ikran):
        text_content = random.choice(text_in_ikran)
        self.current_target_text = text_content
        self.display_text_edit_1.setText(text_content)
        self.input_line_edit_1.clear()
        self.stacked_widget.setCurrentIndex(1)
        self.input_line_edit_1.setFocus()
        self.end_test_logic()

    def start_level_handler1(self, mode):

        self.current_mode = mode
        text_list = self.short_sentences_for_printing() if mode == 'short_sentences' else \
            self.long_sentences_for_printing()
        text = random.choice(text_list)
        self.current_target_text = text
        self.display_text_edit_2.setText(text)
        self.input_line_edit_2.clear()
        self.stacked_widget.setCurrentIndex(2)
        self.input_line_edit_2.setFocus()
        self.end_test_logic()

    # запускает текст для печати и подготавливает все необходимое для начала тренировки

    def start_test_func(self):
        if not self.test_in_progress:
            self.test_in_progress = True
            self.chars_typed = 0
            self.correct_chars = 0
            self.no_correct_chars = 0
            self.elapsed_time = 0

            if self.stacked_widget.currentIndex() == 1:
                self.input_line_edit_1.setDisabled(False)
                self.input_line_edit_1.setFocus()
            else:
                self.input_line_edit_2.setDisabled(False)
                self.input_line_edit_2.setFocus()

            self.qt_timer_object.start(1000)
            self.st.setText('Завершить (Enter)')
            self.st2.setText('Завершить (Enter)')
            self.enterr = False

    def back_level_func(self):
        self.end_test_logic()
        self.stacked_widget.setCurrentIndex(0)

    def repeat_test_func(self):
        self.end_test_logic()
        self.start_test_func()

    def stop_funs(self):
        self.qt_timer_object.stop()
        self.escc = False
        self.input_line_edit_1.setDisabled(True)
        self.input_line_edit_2.setDisabled(True)
        self.stop.setText('Продолжить (esc)')
        self.stop2.setText('Продолжить (esc)')

    def prodol(self):
        self.qt_timer_object.start()
        self.escc = True
        self.input_line_edit_1.setDisabled(False)
        self.input_line_edit_2.setDisabled(False)
        self.stop.setText('Стоп (esc)')
        self.stop2.setText('Стоп (esc)')

    def next_func(self):
        if self.current_mode:
            self.start_level_handler1(self.current_mode)

    # ведет подсчет результатов

    def end_test_func(self):
        self.end_test_logic()
        t = max(self.elapsed_time, 1)
        total_chars = self.chars_typed
        self.wpm = int((total_chars / t) * 60)
        if total_chars > 0:
            self.accuracy_rate = ((total_chars - self.no_correct_chars) / total_chars) * 100
        else:
            self.accuracy_rate = 0.0

        self.timer_label1.setText(f'Время: {t}с')
        self.words_in_minute_res.setText(f'Символов в минуту: {self.wpm}')
        self.accuracy_res.setText(f'Точность: {self.accuracy_rate:.2f}%')
        self.characters_entered_res.setText(f'Набрано символов: {self.chars_typed}')

        self.stacked_widget.setCurrentIndex(3)

    def end_test_logic(self):
        if self.test_in_progress:
            self.test_in_progress = False
            self.qt_timer_object.stop()
            self.input_line_edit_1.setDisabled(True)
            self.input_line_edit_1.clear()
            self.input_line_edit_2.setDisabled(True)
            self.input_line_edit_2.clear()
            self.st.setText('Начать тест (esc)')
            self.st2.setText('Начать тест (esc)')
            self.enterr = True

    def timer_update(self):
        self.elapsed_time += 1
        if self.stacked_widget.currentIndex() == 1:
            self.timer_label.setText(f'Время: {self.elapsed_time}с')
        elif self.stacked_widget.currentIndex() == 2:
            self.timer_label2.setText(f'Время: {self.elapsed_time}с')

    # проверка орфографии

    def check_input(self, user_input):
        if not self.test_in_progress:
            return
        if self.stacked_widget.currentIndex() == 1:
            target_text = self.display_text_edit_1.toPlainText()
            display = self.display_text_edit_1
        else:
            target_text = self.display_text_edit_2.toPlainText()
            display = self.display_text_edit_2
        self.chars_typed = len(user_input)
        self.correct_chars = 0
        self.no_correct_chars = 0
        html = ""
        for i, char in enumerate(target_text):
            if i < len(user_input):
                if user_input[i] == char:
                    html += f'<span style="color:green;">{char}</span>'
                    self.correct_chars += 1
                else:
                    html += f'<span style="color:red;">{char}</span>'
                    self.no_correct_chars += 1
            else:
                html += f'<span style="color:black;">{char}</span>'
        display.setHtml(html)
        if len(user_input) == len(target_text):
            self.end_test_func()

    # обробатывает клавиши управления esc, enter

    def keyPressEvent(self, event):

        if self.stacked_widget.currentIndex() in (1, 2):
            if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                if not self.test_in_progress:
                    if self.enterr == True:
                        self.start_test_func()
                        event.accept()
                        return
                elif self.test_in_progress:
                    if self.enterr == False:
                        self.end_test_func()
                        event.accept()
                        return
            if event.key() == Qt.Key.Key_Escape:
                if self.test_in_progress:
                    if self.escc == True:
                        self.stop_funs()
                        event.accept()
                        return
                    else:
                        self.prodol()
                        event.accept()
                        return

        super().keyPressEvent(event)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = FastPrintingSimulator()
    window.show()
    sys.exit(app.exec())
