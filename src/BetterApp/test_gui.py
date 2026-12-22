import unittest
from types import SimpleNamespace
from unittest.mock import patch

import Gui


class ResultsDisplayTests(unittest.TestCase):
    def setUp(self):
        self.app = Gui.Application.__new__(Gui.Application)
        self.app.root = object()
        self.app.Luminosity_1_entry = SimpleNamespace(get=lambda: "1")
        self.app.Luminosity_2_entry = SimpleNamespace(get=lambda: "1")
        self.app.Sep_entry = SimpleNamespace(get=lambda: "4")
        self.app.Binary_Check_var = SimpleNamespace(get=lambda: 0)
        self.app.optionmenu1_var = SimpleNamespace(get=lambda: "S-type")

    @patch("builtins.print")
    @patch("Gui.tk.Label")
    @patch("Gui.tk.Toplevel")
    def test_popup_shows_results_for_each_system_type(self, toplevel, label, _print):
        def result_texts():
            return [call.kwargs["text"] for call in label.call_args_list]

        self.app.Luminosity_2_entry = SimpleNamespace(get=lambda: "")
        self.app.Func_Crunch()
        toplevel.assert_called_with(self.app.root)
        toplevel.return_value.title.assert_called_with("Results")
        self.assertIn("Earthesque: 1.0", result_texts())
        self.assertFalse(any(text.startswith("Luminosity 2:") for text in result_texts()))

        label.reset_mock()
        self.app.Binary_Check_var = SimpleNamespace(get=lambda: 1)
        self.app.Luminosity_2_entry = SimpleNamespace(get=lambda: "1")
        self.app.optionmenu1_var = SimpleNamespace(get=lambda: "P-type")
        self.app.Func_Crunch()
        self.assertIn("Combined: 2.0", result_texts())
        self.assertIn("Earthesque: 1.4142135623730951", result_texts())

        label.reset_mock()
        self.app.optionmenu1_var = SimpleNamespace(get=lambda: "S-type")
        self.app.Func_Crunch()
        self.assertIn("Star 1 Earthesque: 1.0", result_texts())
        self.assertIn("Star 2 Earthesque: 1.0", result_texts())
        self.assertIn("Overlap: 0", result_texts())
        self.assertFalse(any(text.startswith("Combined:") for text in result_texts()))

    @patch("Gui.showerror")
    @patch("Gui.tk.Toplevel")
    def test_invalid_input_shows_error_instead_of_results(self, toplevel, showerror):
        for value in ("", "-1", "nan"):
            with self.subTest(value=value):
                self.app.Luminosity_1_entry = SimpleNamespace(get=lambda: value)
                self.app.Func_Crunch()
                showerror.assert_called()
                toplevel.assert_not_called()
                showerror.reset_mock()


if __name__ == "__main__":
    unittest.main()

# this code I had copilot help with since I found it too tedious to write manually