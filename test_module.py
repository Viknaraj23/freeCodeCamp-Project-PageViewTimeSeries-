import unittest
import time_series_visualizer


class LinePlotTestCase(unittest.TestCase):

    def setUp(self):
        self.fig = time_series_visualizer.draw_line_plot()
        self.ax = self.fig.axes[0]

    def test_title(self):
        self.assertEqual(
            self.ax.get_title(),
            "Daily freeCodeCamp Forum Page Views 5/2016-12/2019"
        )

    def test_axis_labels(self):
        self.assertEqual(self.ax.get_xlabel(), "Date")
        self.assertEqual(self.ax.get_ylabel(), "Page Views")


class BarPlotTestCase(unittest.TestCase):

    def setUp(self):
        self.fig = time_series_visualizer.draw_bar_plot()
        self.ax = self.fig.axes[0]

    def test_axis_labels(self):
        self.assertEqual(self.ax.get_xlabel(), "Years")
        self.assertEqual(self.ax.get_ylabel(), "Average Page Views")

    def test_legend_title(self):
        legend = self.ax.get_legend()
        self.assertEqual(legend.get_title().get_text(), "Months")


class BoxPlotTestCase(unittest.TestCase):

    def setUp(self):
        self.fig = time_series_visualizer.draw_box_plot()
        self.ax1 = self.fig.axes[0]
        self.ax2 = self.fig.axes[1]

    def test_year_boxplot_labels(self):
        self.assertEqual(
            self.ax1.get_title(),
            "Year-wise Box Plot (Trend)"
        )
        self.assertEqual(self.ax1.get_xlabel(), "Year")
        self.assertEqual(self.ax1.get_ylabel(), "Page Views")

    def test_month_boxplot_labels(self):
        self.assertEqual(
            self.ax2.get_title(),
            "Month-wise Box Plot (Seasonality)"
        )
        self.assertEqual(self.ax2.get_xlabel(), "Month")
        self.assertEqual(self.ax2.get_ylabel(), "Page Views")

    def test_month_order(self):
        actual = [
            label.get_text()
            for label in self.ax2.get_xticklabels()
        ]

        expected = [
            "Jan", "Feb", "Mar", "Apr", "May", "Jun",
            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
        ]

        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()