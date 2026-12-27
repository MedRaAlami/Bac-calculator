import unittest
from unittest.mock import patch
from bac_calcul import getscore, getchoice, getname
from bac_calcul import get_student_info
from bac_calcul import get_regional_scores
from bac_calcul import get_national_scores
from bac_calcul import get_overall_result


class TestGetScore(unittest.TestCase):

    @patch("builtins.input", side_effect=["abc", "nan", "inf", "-inf", "21", "15.5"])
    def test_invalid_inputs_then_valid_score(self, mock_input):
        result = getscore("Grade: ")

        self.assertEqual(result, 15.5)
        self.assertEqual(mock_input.call_count, 6)

    @patch("builtins.input", side_effect=["0"])
    def test_accepts_zero(self, mock_input):
        self.assertEqual(getscore("Grade: "), 0.0)

    @patch("builtins.input", side_effect=["20"])
    def test_accepts_twenty(self, mock_input):
        self.assertEqual(getscore("Grade: "), 20.0)


class TestGetChoice(unittest.TestCase):

    @patch("builtins.input", side_effect=["abc", "4", "2"])
    def test_invalid_choices_then_valid_choice(self, mock_input):
        result = getchoice("Choice: ", [1, 2, 3])

        self.assertEqual(result, 2)
        self.assertEqual(mock_input.call_count, 3)


class TestGetName(unittest.TestCase):

    @patch("builtins.input", side_effect=["", "123", "Ryan@", "  Mohamed Rayan  "])
    def test_invalid_names_then_valid_name(self, mock_input):
        result = getname("Name: ")

        self.assertEqual(result, "Mohamed Rayan")
        self.assertEqual(mock_input.call_count, 4)

class TestGetStudentInfo(unittest.TestCase):

    @patch("builtins.input", side_effect=["Mohamed Rayan", "El Alami"])
    def test_returns_student_information(self, mock_input):
        result = get_student_info()

        self.assertEqual(result, {
            "first_name": "Mohamed Rayan",
            "last_name": "El Alami"
        })
        self.assertEqual(mock_input.call_count, 2)

class TestRegionalScores(unittest.TestCase):

    @patch("builtins.input", side_effect=["12", "12", "12", "12"])
    def test_science_regional_average(self, mock_input):
        result = get_regional_scores(1)

        self.assertEqual(result, 12.0)
        self.assertEqual(mock_input.call_count, 4)

    @patch("builtins.input", side_effect=["12", "12", "12", "12"])
    def test_economics_regional_average(self, mock_input):
        result = get_regional_scores(2)

        self.assertEqual(result, 12.0)
        self.assertEqual(mock_input.call_count, 4)

    @patch("builtins.input", side_effect=["12", "12", "12"])
    def test_science_technology_regional_average(self, mock_input):
        result = get_regional_scores(3)

        self.assertEqual(result, 12.0)
        self.assertEqual(mock_input.call_count, 3)

class TestNationalScores(unittest.TestCase):

    @patch("builtins.input", side_effect=["1", "1", "1", "12", "12", "12", "12", "12"])
    def test_science_math_a(self, mock_input):
        result = get_national_scores(1)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 8)

    @patch("builtins.input", side_effect=["1", "1", "2", "12", "12", "12", "12", "12"])
    def test_science_math_b(self, mock_input):
        result = get_national_scores(1)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 8)

    @patch("builtins.input", side_effect=["1", "2", "12", "12", "12", "12", "12"])
    def test_science_math_switch_to_physical(self, mock_input):
        result = get_national_scores(1)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 7)

    @patch("builtins.input", side_effect=["2", "1", "12", "12", "12", "12", "12"])
    def test_experimental_physical_sciences(self, mock_input):
        result = get_national_scores(1)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 7)

    @patch("builtins.input", side_effect=["2", "2", "12", "12", "12", "12", "12"])
    def test_experimental_life_earth_sciences(self, mock_input):
        result = get_national_scores(1)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 7)

    @patch("builtins.input", side_effect=["2", "3", "12", "12", "12", "12", "12", "12"])
    def test_experimental_agronomic_sciences(self, mock_input):
        result = get_national_scores(1)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 8)

    @patch("builtins.input", side_effect=["1", "12", "12", "12", "12", "12", "12"])
    def test_economic_sciences(self, mock_input):
        result = get_national_scores(2)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 7)

    @patch("builtins.input", side_effect=["2", "12", "12", "12", "12", "12", "12"])
    def test_accounting_management_sciences(self, mock_input):
        result = get_national_scores(2)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 7)

    @patch("builtins.input", side_effect=["1", "12", "12", "12", "12", "12"])
    def test_electrical_science_technology(self, mock_input):
        result = get_national_scores(3)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 6)

    @patch("builtins.input", side_effect=["2", "12", "12", "12", "12", "12"])
    def test_mechanical_science_technology(self, mock_input):
        result = get_national_scores(3)

        self.assertEqual(result, (12.0, False))
        self.assertEqual(mock_input.call_count, 6)

    @patch("builtins.input", side_effect=["1", "0", "12", "12", "12", "12"])
    def test_zero_grade_in_national_exam(self, mock_input):
        result = get_national_scores(3)

        self.assertEqual(result, (8.5, True))
        self.assertEqual(mock_input.call_count, 6)

class TestOverallResult(unittest.TestCase):

    @patch("builtins.input", side_effect=["1", "12"])
    @patch("builtins.print")
    def test_direct_continuous_assessment(self, mock_print, mock_input):
        student = {
            "first_name": "Test",
            "last_name": "Student"
        }

        get_overall_result(student, 12.0, 12.0, False)

        printed_output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("12.0", printed_output)
        self.assertIn("Merit", printed_output)
        self.assertEqual(mock_input.call_count, 2)

    @patch("builtins.input", side_effect=["2", "14", "16"])
    @patch("builtins.print")
    def test_semester_scores(self, mock_print, mock_input):
        student = {
            "first_name": "Test",
            "last_name": "Student"
        }

        get_overall_result(student, 12.0, 12.0, False)

        printed_output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("15.0", printed_output)
        self.assertIn("12.75", printed_output)
        self.assertIn("Merit", printed_output)
        self.assertEqual(mock_input.call_count, 3)

    def test_classification_boundaries(self):
        student = {
            "first_name": "Test",
            "last_name": "Student"
        }

        test_cases = [
            (7, "To the remedial exam"),
            (10, "Pass"),
            (12, "Merit"),
            (14, "Distinction"),
            (16, "High distinction")
        ]

        for average, expected in test_cases:
            with self.subTest(average=average):
                with patch("builtins.input", side_effect=["1", str(average)]):
                    with patch("builtins.print") as mock_print:
                        get_overall_result(
                            student, average, average, False
                        )

                printed_output = " ".join(
                    str(call) for call in mock_print.call_args_list
                )

                self.assertIn(expected, printed_output)

    @patch("builtins.input", side_effect=["1", "18"])
    @patch("builtins.print")
    def test_zero_grade_overrides_high_average(self, mock_print, mock_input):
        student = {
            "first_name": "Test",
            "last_name": "Student"
        }

        get_overall_result(student, 18.0, 18.0, True)

        printed_output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("18.0", printed_output)
        self.assertIn("0 in one of the national exam subjects", printed_output)
        self.assertNotIn("High distinction", printed_output)
        self.assertEqual(mock_input.call_count, 2)

    @patch("builtins.input", side_effect=["1", "6.99"])
    @patch("builtins.print")
    def test_repeating_below_seven(self, mock_print, mock_input):
        student = {
            "first_name": "Test",
            "last_name": "Student"
        }

        get_overall_result(student, 6.99, 6.99, False)

        printed_output = " ".join(
            str(call) for call in mock_print.call_args_list
        )

        self.assertIn("6.99", printed_output)
        self.assertIn("Repeating the second year", printed_output)
        self.assertEqual(mock_input.call_count, 2)

if __name__ == "__main__":
    unittest.main()
