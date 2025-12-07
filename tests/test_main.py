import unittest
from unittest.mock import patch, call
from src import main
from datetime import datetime, timedelta

class TestStartCommand(unittest.TestCase):

    @patch('src.main.data_manager.read_data')
    @patch('src.main.data_manager.write_data')
    @patch('src.main.datetime')
    def test_start_new_session(self, mock_datetime, mock_write_data, mock_read_data):
        mock_read_data.return_value = {"projects": {}, "active_session": None}
        mock_datetime.now.return_value = datetime(2024, 1, 1, 12, 0, 0)
        
        main.start("test-project")
        
        expected_data = {
            "projects": {"test-project": []},
            "active_session": {
                "project_name": "test-project",
                "start_time": "2024-01-01T12:00:00"
            }
        }
        mock_write_data.assert_called_once_with(expected_data)

    @patch('src.main.data_manager.read_data')
    @patch('src.main.data_manager.write_data')
    @patch('sys.stderr')
    def test_start_with_active_session(self, mock_stderr, mock_write_data, mock_read_data):
        mock_read_data.return_value = {
            "projects": {},
            "active_session": {"project_name": "existing-project"}
        }
        
        with self.assertRaises(SystemExit):
            main.start("new-project")
            
        mock_write_data.assert_not_called()
        self.assertTrue(mock_stderr.write.called)

class TestStopCommand(unittest.TestCase):

    @patch('src.main.data_manager.read_data')
    @patch('src.main.data_manager.write_data')
    @patch('src.main.datetime')
    def test_stop_active_session(self, mock_datetime, mock_write_data, mock_read_data):
        start_time = datetime(2024, 1, 1, 12, 0, 0)
        end_time = start_time + timedelta(hours=1)
        mock_datetime.now.return_value = end_time
        mock_datetime.fromisoformat.return_value = start_time
        
        mock_read_data.return_value = {
            "projects": {"test-project": []},
            "active_session": {
                "project_name": "test-project",
                "start_time": start_time.isoformat()
            }
        }
        
        main.stop()
        
        written_data = mock_write_data.call_args[0][0]
        self.assertIsNone(written_data["active_session"])
        self.assertEqual(len(written_data["projects"]["test-project"]), 1)
        self.assertAlmostEqual(written_data["projects"]["test-project"][0]["duration"], 3600)

    @patch('src.main.data_manager.read_data')
    @patch('sys.stderr')
    def test_stop_no_active_session(self, mock_stderr, mock_read_data):
        mock_read_data.return_value = {"projects": {}, "active_session": None}
        
        with self.assertRaises(SystemExit):
            main.stop()
        self.assertTrue(mock_stderr.write.called)


class TestStatusCommand(unittest.TestCase):

    @patch('src.main.data_manager.read_data')
    @patch('builtins.print')
    def test_status_no_active_session(self, mock_print, mock_read_data):
        mock_read_data.return_value = {"active_session": None}
        main.status()
        mock_print.assert_called_with("No active time tracking session.")

    @patch('src.main.data_manager.read_data')
    @patch('src.main.datetime')
    @patch('builtins.print')
    def test_status_with_active_session(self, mock_print, mock_datetime, mock_read_data):
        start_time = datetime(2024, 1, 1, 12, 0, 0)
        current_time = start_time + timedelta(minutes=30)
        mock_datetime.now.return_value = current_time
        mock_datetime.fromisoformat.return_value = start_time
        
        mock_read_data.return_value = {
            "active_session": {
                "project_name": "active-project",
                "start_time": start_time.isoformat()
            }
        }
        
        main.status()
        
        mock_print.assert_any_call("Active session for project 'active-project'.")
        mock_print.assert_any_call("Elapsed time: 1800.00 seconds.")

if __name__ == '__main__':
    unittest.main()
