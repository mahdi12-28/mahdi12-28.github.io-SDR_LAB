#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: SDR Lab 05 - pulse shaping simulation (no hardware)
# Author: SDR Lab
# GNU Radio version: 3.10.12.0

from PyQt5 import Qt
from gnuradio import qtgui
from PyQt5 import QtCore
from PyQt5.QtCore import QObject, pyqtSlot
from gnuradio import analog
from gnuradio import blocks
import numpy
from gnuradio import digital
from gnuradio import filter
from gnuradio.filter import firdes
from gnuradio import gr
from gnuradio.fft import window
import sys
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
import cmath
import lab05_sim_eye_meter as eye_meter  # embedded python block
import math
import sip
import threading



class lab05_sim(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "SDR Lab 05 - pulse shaping simulation (no hardware)", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("SDR Lab 05 - pulse shaping simulation (no hardware)")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("gnuradio/flowgraphs", "lab05_sim")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)
        self.flowgraph_started = threading.Event()

        ##################################################
        # Variables
        ##################################################
        self.sps = sps = 30
        self.span = span = 11
        self.samp_rate = samp_rate = 1e6
        self.noise_amp = noise_amp = 0
        self.mode = mode = 0
        self.alpha = alpha = 0.35

        ##################################################
        # Blocks
        ##################################################

        self._sps_range = qtgui.Range(1, 31, 1, 30, 200)
        self._sps_win = qtgui.RangeWidget(self._sps_range, self.set_sps, "Filter length (symbols)", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._sps_win)
        # Create the options list
        self._mode_options = [0, 1]
        # Create the labels list
        self._mode_labels = ['Random symbols', 'Single pulse']
        # Create the combo box
        self._mode_tool_bar = Qt.QToolBar(self)
        self._mode_tool_bar.addWidget(Qt.QLabel("Source" + ": "))
        self._mode_combo_box = Qt.QComboBox()
        self._mode_tool_bar.addWidget(self._mode_combo_box)
        for _label in self._mode_labels: self._mode_combo_box.addItem(_label)
        self._mode_callback = lambda i: Qt.QMetaObject.invokeMethod(self._mode_combo_box, "setCurrentIndex", Qt.Q_ARG("int", self._mode_options.index(i)))
        self._mode_callback(self.mode)
        self._mode_combo_box.currentIndexChanged.connect(
            lambda i: self.set_mode(self._mode_options[i]))
        # Create the radio buttons
        self.top_layout.addWidget(self._mode_tool_bar)
        self._alpha_range = qtgui.Range(0.05, 1.0, 0.05, 0.35, 200)
        self._alpha_win = qtgui.RangeWidget(self._alpha_range, self.set_alpha, "Roll-off factor alpha", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._alpha_win)
        self.to_symbols = digital.chunks_to_symbols_bf([-1, 1], 1)
        self.throttle = blocks.throttle( gr.sizeof_float*1, (samp_rate/sps), True, 0 if "auto" == "auto" else max( int(float(0.1) * (samp_rate/sps)) if "auto" == "time" else int(0.1), 1) )
        self.spec = qtgui.freq_sink_f(
            4096, #size
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "Spectra: rectangular, RRC, raised cosine", #name
            3,
            None # parent
        )
        self.spec.set_update_time(0.10)
        self.spec.set_y_axis((-120), 0)
        self.spec.set_y_label('Relative Gain', 'dB')
        self.spec.set_trigger_mode(qtgui.TRIG_MODE_FREE, 0.0, 0, "")
        self.spec.enable_autoscale(False)
        self.spec.enable_grid(True)
        self.spec.set_fft_average(0.1)
        self.spec.enable_axis_labels(True)
        self.spec.enable_control_panel(True)
        self.spec.set_fft_window_normalized(False)


        self.spec.set_plot_pos_half(not True)

        labels = ['rectangular', 'RRC', 'raised cosine', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(3):
            if len(labels[i]) == 0:
                self.spec.set_line_label(i, "Data {0}".format(i))
            else:
                self.spec.set_line_label(i, labels[i])
            self.spec.set_line_width(i, widths[i])
            self.spec.set_line_color(i, colors[i])
            self.spec.set_line_alpha(i, alphas[i])

        self._spec_win = sip.wrapinstance(self.spec.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._spec_win)
        self.source_select = blocks.selector(gr.sizeof_float*1,mode,0)
        self.source_select.set_enabled(True)
        self.scope = qtgui.time_sink_f(
            (sps*40), #size
            samp_rate, #samp_rate
            "Rectangular, RRC and raised-cosine signals (aligned)", #name
            3, #number of inputs
            None # parent
        )
        self.scope.set_update_time(0.10)
        self.scope.set_y_axis(-1.5, 1.5)

        self.scope.set_y_label('Amplitude', "")

        self.scope.enable_tags(True)
        self.scope.set_trigger_mode(qtgui.TRIG_MODE_NORM, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.scope.enable_autoscale(False)
        self.scope.enable_grid(True)
        self.scope.enable_axis_labels(True)
        self.scope.enable_control_panel(True)
        self.scope.enable_stem_plot(False)


        labels = ['rectangular', 'RRC (transmitted)', 'raised cosine (after matched filter)', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(3):
            if len(labels[i]) == 0:
                self.scope.set_line_label(i, "Data {0}".format(i))
            else:
                self.scope.set_line_label(i, labels[i])
            self.scope.set_line_width(i, widths[i])
            self.scope.set_line_color(i, colors[i])
            self.scope.set_line_style(i, styles[i])
            self.scope.set_line_marker(i, markers[i])
            self.scope.set_line_alpha(i, alphas[i])

        self._scope_win = sip.wrapinstance(self.scope.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._scope_win)
        self.rrc_tx = filter.interp_fir_filter_fff(
            sps,
            firdes.root_raised_cosine(
                sps,
                samp_rate,
                (samp_rate/sps),
                alpha,
                (span*sps + 1)))
        self.rrc_rx = filter.fir_filter_fff(
            1,
            firdes.root_raised_cosine(
                1,
                samp_rate,
                (samp_rate/sps),
                alpha,
                (span*sps + 1)))
        self.rect_pulse = blocks.repeat(gr.sizeof_float*1, sps)
        self.one_pulse = blocks.vector_source_f([1.0] + [0.0]*61, True, 1, [])
        self._noise_amp_range = qtgui.Range(0, 2, 0.01, 0, 200)
        self._noise_amp_win = qtgui.RangeWidget(self._noise_amp_range, self.set_noise_amp, "Noise (rms)", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._noise_amp_win)
        self.noise = analog.noise_source_f(analog.GR_GAUSSIAN, noise_amp, 0)
        self.eye_rrc = qtgui.eye_sink_f(
            (sps*200), #size
            samp_rate, #samp_rate
            1, #number of inputs
            None
        )
        self.eye_rrc.set_update_time(0.10)
        self.eye_rrc.set_samp_per_symbol(sps)
        self.eye_rrc.set_y_axis(-2, 2)

        self.eye_rrc.set_y_label('Amplitude', "")

        self.eye_rrc.enable_tags(True)
        self.eye_rrc.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.eye_rrc.enable_autoscale(False)
        self.eye_rrc.enable_grid(True)
        self.eye_rrc.enable_axis_labels(True)
        self.eye_rrc.enable_control_panel(False)


        labels = ['Signal 1', 'Signal 2', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'blue', 'blue', 'blue', 'blue',
            'blue', 'blue', 'blue', 'blue', 'blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(1):
            if len(labels[i]) == 0:
                self.eye_rrc.set_line_label(i, "Eye[Data {0}]".format(i))
            else:
                self.eye_rrc.set_line_label(i, labels[i])
            self.eye_rrc.set_line_width(i, widths[i])
            self.eye_rrc.set_line_color(i, colors[i])
            self.eye_rrc.set_line_style(i, styles[i])
            self.eye_rrc.set_line_marker(i, markers[i])
            self.eye_rrc.set_line_alpha(i, alphas[i])

        self._eye_rrc_win = sip.wrapinstance(self.eye_rrc.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._eye_rrc_win)
        self.eye_rc = qtgui.eye_sink_f(
            (sps*200), #size
            samp_rate, #samp_rate
            1, #number of inputs
            None
        )
        self.eye_rc.set_update_time(0.10)
        self.eye_rc.set_samp_per_symbol(sps)
        self.eye_rc.set_y_axis(-2, 2)

        self.eye_rc.set_y_label('Amplitude (After Matched Filter)', "")

        self.eye_rc.enable_tags(True)
        self.eye_rc.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.eye_rc.enable_autoscale(False)
        self.eye_rc.enable_grid(True)
        self.eye_rc.enable_axis_labels(True)
        self.eye_rc.enable_control_panel(False)


        labels = ['Signal 1', 'Signal 2', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'blue', 'blue', 'blue', 'blue',
            'blue', 'blue', 'blue', 'blue', 'blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(1):
            if len(labels[i]) == 0:
                self.eye_rc.set_line_label(i, "Eye[Data {0}]".format(i))
            else:
                self.eye_rc.set_line_label(i, labels[i])
            self.eye_rc.set_line_width(i, widths[i])
            self.eye_rc.set_line_color(i, colors[i])
            self.eye_rc.set_line_style(i, styles[i])
            self.eye_rc.set_line_marker(i, markers[i])
            self.eye_rc.set_line_alpha(i, alphas[i])

        self._eye_rc_win = sip.wrapinstance(self.eye_rc.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._eye_rc_win)
        self.eye_num = qtgui.number_sink(
            gr.sizeof_float,
            0,
            qtgui.NUM_GRAPH_NONE,
            3,
            None # parent
        )
        self.eye_num.set_update_time(0.10)
        self.eye_num.set_title("Eye meter")

        labels = ["Eye opening (0..1)", "Eye width (fraction of T)", "Best sampling phase", '', '',
            '', '', '', '', '']
        units = ['', '', '', '', '',
            '', '', '', '', '']
        colors = [("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"),
            ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black")]
        factor = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]

        for i in range(3):
            self.eye_num.set_min(i, 0)
            self.eye_num.set_max(i, 10)
            self.eye_num.set_color(i, colors[i][0], colors[i][1])
            if len(labels[i]) == 0:
                self.eye_num.set_label(i, "Data {0}".format(i))
            else:
                self.eye_num.set_label(i, labels[i])
            self.eye_num.set_unit(i, units[i])
            self.eye_num.set_factor(i, factor[i])

        self.eye_num.enable_autoscale(False)
        self._eye_num_win = sip.wrapinstance(self.eye_num.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._eye_num_win)
        self.eye_meter = eye_meter.blk(sps=sps, nsym=500)
        self.channel = blocks.add_vff(1)
        self.bits = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 2, 10000))), True)
        self.align_rrc = blocks.delay(gr.sizeof_float*1, (span*sps//2))
        self.align_rect = blocks.delay(gr.sizeof_float*1, (span*sps))


        ##################################################
        # Connections
        ##################################################
        self.connect((self.align_rect, 0), (self.scope, 0))
        self.connect((self.align_rrc, 0), (self.scope, 1))
        self.connect((self.bits, 0), (self.to_symbols, 0))
        self.connect((self.channel, 0), (self.eye_meter, 0))
        self.connect((self.channel, 0), (self.eye_rrc, 0))
        self.connect((self.channel, 0), (self.rrc_rx, 0))
        self.connect((self.eye_meter, 1), (self.eye_num, 1))
        self.connect((self.eye_meter, 2), (self.eye_num, 2))
        self.connect((self.eye_meter, 0), (self.eye_num, 0))
        self.connect((self.noise, 0), (self.channel, 1))
        self.connect((self.one_pulse, 0), (self.source_select, 1))
        self.connect((self.rect_pulse, 0), (self.align_rect, 0))
        self.connect((self.rect_pulse, 0), (self.spec, 0))
        self.connect((self.rrc_rx, 0), (self.eye_rc, 0))
        self.connect((self.rrc_rx, 0), (self.scope, 2))
        self.connect((self.rrc_rx, 0), (self.spec, 2))
        self.connect((self.rrc_tx, 0), (self.align_rrc, 0))
        self.connect((self.rrc_tx, 0), (self.channel, 0))
        self.connect((self.rrc_tx, 0), (self.spec, 1))
        self.connect((self.source_select, 0), (self.throttle, 0))
        self.connect((self.throttle, 0), (self.rect_pulse, 0))
        self.connect((self.throttle, 0), (self.rrc_tx, 0))
        self.connect((self.to_symbols, 0), (self.source_select, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("gnuradio/flowgraphs", "lab05_sim")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_sps(self):
        return self.sps

    def set_sps(self, sps):
        self.sps = sps
        self.align_rect.set_dly(int((self.span*self.sps)))
        self.align_rrc.set_dly(int((self.span*self.sps//2)))
        self.eye_meter.sps = self.sps
        self.eye_rc.set_samp_per_symbol(self.sps)
        self.eye_rrc.set_samp_per_symbol(self.sps)
        self.rect_pulse.set_interpolation(self.sps)
        self.rrc_rx.set_taps(firdes.root_raised_cosine(1, self.samp_rate, (self.samp_rate/self.sps), self.alpha, (self.span*self.sps + 1)))
        self.rrc_tx.set_taps(firdes.root_raised_cosine(self.sps, self.samp_rate, (self.samp_rate/self.sps), self.alpha, (self.span*self.sps + 1)))
        self.throttle.set_sample_rate((self.samp_rate/self.sps))

    def get_span(self):
        return self.span

    def set_span(self, span):
        self.span = span
        self.align_rect.set_dly(int((self.span*self.sps)))
        self.align_rrc.set_dly(int((self.span*self.sps//2)))
        self.rrc_rx.set_taps(firdes.root_raised_cosine(1, self.samp_rate, (self.samp_rate/self.sps), self.alpha, (self.span*self.sps + 1)))
        self.rrc_tx.set_taps(firdes.root_raised_cosine(self.sps, self.samp_rate, (self.samp_rate/self.sps), self.alpha, (self.span*self.sps + 1)))

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.eye_rc.set_samp_rate(self.samp_rate)
        self.eye_rrc.set_samp_rate(self.samp_rate)
        self.rrc_rx.set_taps(firdes.root_raised_cosine(1, self.samp_rate, (self.samp_rate/self.sps), self.alpha, (self.span*self.sps + 1)))
        self.rrc_tx.set_taps(firdes.root_raised_cosine(self.sps, self.samp_rate, (self.samp_rate/self.sps), self.alpha, (self.span*self.sps + 1)))
        self.scope.set_samp_rate(self.samp_rate)
        self.spec.set_frequency_range(0, self.samp_rate)
        self.throttle.set_sample_rate((self.samp_rate/self.sps))

    def get_noise_amp(self):
        return self.noise_amp

    def set_noise_amp(self, noise_amp):
        self.noise_amp = noise_amp
        self.noise.set_amplitude(self.noise_amp)

    def get_mode(self):
        return self.mode

    def set_mode(self, mode):
        self.mode = mode
        self._mode_callback(self.mode)
        self.source_select.set_input_index(self.mode)

    def get_alpha(self):
        return self.alpha

    def set_alpha(self, alpha):
        self.alpha = alpha
        self.rrc_rx.set_taps(firdes.root_raised_cosine(1, self.samp_rate, (self.samp_rate/self.sps), self.alpha, (self.span*self.sps + 1)))
        self.rrc_tx.set_taps(firdes.root_raised_cosine(self.sps, self.samp_rate, (self.samp_rate/self.sps), self.alpha, (self.span*self.sps + 1)))




def main(top_block_cls=lab05_sim, options=None):

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()
    tb.flowgraph_started.set()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
