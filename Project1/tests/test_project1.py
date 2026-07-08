import unittest
from unittest.mock import patch

from project1 import *
from simulation import *
import unit_test_cases

from pathlib import Path
import contextlib
import io
import tempfile

class TestPropagationModel(unittest.TestCase):

    def test_extracting_text_from_lines(self):
        s = Simulation()
        self.assertEqual(s.length(), -1)
        lines = ['#Commenting', '#This is a comment', '\n', 'LENGTH 9999\n']
        s.set_data(lines)
        self.assertEqual(s.length(), 9999)

    def test_extracting_text_from_file(self):
        with tempfile.NamedTemporaryFile(mode='w', delete_on_close=False) as my_temp_file:
            my_temp_file.write('LENGTH 9999\n')
            my_temp_file.close()

            with open(my_temp_file.name, 'r') as the_file:
                path = Path(the_file.name)
                s = Simulation()
                self.assertEqual(s.length(), -1)
                s.set_data(getting_data(path))
                self.assertEqual(s.length(), 9999)

    def test_simulation_length_is_initially_processed(self):
        s = Simulation()
        self.assertEqual(s.length(), -1)
        lines = ['LENGTH 9999\n']
        s.set_data(lines)
        self.assertEqual(s.length(), 9999)

    def test_device_initially_has_given_id(self):
        for i in range(100):
            dev = Device(i)
            self.assertEqual(dev.get_id(), i)

    def test_device_initially_has_empty_propagation_set_which_is_dictionary(self):
        dev = Device(1)
        self.assertEqual(dev.propagation_set(), {})
        self.assertEqual(type(dev.propagation_set()), type(dict()))

    def test_adding_target_device_adds_it_to_propagation_set(self):
        dev = Device(1)
        for i in range(20):
            dev.set_target(i, i+10)
        self.assertEqual(len(dev.propagation_set()), 20)
        for i in range(20):
            self.assertEqual(dev.propagation_set()[i], i+10)

    def test_setting_an_alert_adds_it(self):
        dev = Device(1)
        try:
            dev.alert_status('OhNo')
            self.fail('Alert should not exist in device alerts.')
        except KeyError:
            pass
        dev.set_alert('OhNo')
        self.assertEqual(dev.alert_status('OhNo'), 1)
        dev.set_alert('Alert')
        self.assertEqual([dev.alert_status('OhNo'), dev.alert_status('Alert')], [True,True])

    def test_cancelling_an_alert_changes_status(self):
        dev = Device(1)
        dev.set_alert('OhNo')
        self.assertEqual(dev.alert_status('OhNo'), 1)
        dev.set_alert('Alert')
        self.assertEqual([dev.alert_status('OhNo'), dev.alert_status('Alert')], [True,True])
        dev.cancel_alert('OhNo')
        self.assertEqual([dev.alert_status('OhNo'), dev.alert_status('Alert')], [False,True])
        dev.cancel_alert('Alert')
        self.assertEqual([dev.alert_status('OhNo'), dev.alert_status('Alert')], [False,False])

    def test_inputs_and_outputs(self):
        for testname, given, result in unit_test_cases.create_test_cases():
            with self.subTest(testname, given=given, result=result):
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    with tempfile.NamedTemporaryFile(mode='w', delete_on_close=False) as my_temp_file:
                        my_temp_file.write(given)
                        my_temp_file.close()

                        with open(my_temp_file.name, 'r') as the_file:
                            path = Path(the_file.name)
                            s = Simulation()
                            s.set_data(getting_data(path))
                            s.pass_time()
                            self.assertEqual(output.getvalue(), result.replace('    ', '')[1:])

    def test_if_file_doesnt_exist_prints_file_not_found(self):
        with patch('builtins.input', return_value='fsdjskdfhs.jdsudhf.hufwseur'):
            #this is reasonable because no conceivable file will ever be named fsdjskdfhs.jdsudhf.hufwseur
            with contextlib.redirect_stdout(io.StringIO()) as output:
                main()
                self.assertEqual(output.getvalue(), 'FILE NOT FOUND\n')

if __name__ == '__main__':
    unittest.main()