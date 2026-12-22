import unittest
from types import SimpleNamespace
from unittest.mock import mock_open, patch

import Gui


class ResultsDisplayTests(unittest.TestCase):
    def setUp(self):
        self.app = Gui.Application.__new__(Gui.Application)
        self.app.root = object()
        self.app.Luminosity_1_entry = SimpleNamespace(get=lambda: "1")
        self.app.Luminosity_2_entry = SimpleNamespace(get=lambda: "1")
        self.app.Sep_entry = SimpleNamespace(get=lambda: "4")
        self.app.Binary_Check_var = SimpleNamespace(get=lambda: 0)
        self.app.Save_Check_var = SimpleNamespace(get=lambda: 0)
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

    @patch("builtins.print")
    @patch("Gui.tk.Label")
    @patch("Gui.tk.Toplevel")
    @patch("Gui.Log.save_results")
    def test_unchecked_save_does_not_write(self, save_results, _toplevel, _label, _print):
        self.app.Func_Crunch()
        save_results.assert_not_called()

    @patch("builtins.print")
    @patch("Gui.tk.Label")
    @patch("Gui.tk.Toplevel")
    def test_saving_uses_current_system_type(self, _toplevel, _label, _print):
        self.app.Save_Check_var = SimpleNamespace(get=lambda: 1)
        file = mock_open()
        with patch("builtins.open", file):
            for binary, mode, expected in (
                (1, "S-type", "S-type system"),
                (1, "P-type", "P-type system"),
                (0, "S-type", "single star system"),
            ):
                with self.subTest(expected=expected):
                    self.app.Binary_Check_var = SimpleNamespace(get=lambda: binary)
                    self.app.optionmenu1_var = SimpleNamespace(get=lambda: mode)
                    file().write.reset_mock()
                    self.app.Func_Crunch()
                    output = "".join(call.args[0] for call in file().write.call_args_list)
                    self.assertIn(expected, output)
                    if not binary:
                        self.assertIn("earthesque: 1.0", output)
                        self.assertNotIn("Lm2:", output)

    @patch("builtins.print")
    @patch("Gui.showerror")
    @patch("Gui.tk.Label")
    @patch("Gui.tk.Toplevel")
    def test_save_failure_shows_error_and_results(self, toplevel, _label, showerror, _print):
        self.app.Save_Check_var = SimpleNamespace(get=lambda: 1)
        with patch("Gui.Log.save_results", side_effect=OSError("disk full")):
            self.app.Func_Crunch()
        showerror.assert_called_once_with("Could not save results", "disk full", parent=self.app.root)
        toplevel.assert_called_once_with(self.app.root)


if __name__ == "__main__":
    unittest.main()

# this code I had copilot help with since I found it too tedious to write manually