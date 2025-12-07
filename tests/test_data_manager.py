import json
import unittest
from pathlib import Path
from unittest.mock import patch, mock_open

from src import data_manager

class TestDataManager(unittest.TestCase):

    @patch('pathlib.Path.home')
    def test_get_data_file_path(self, mock_home):
        mock_home.return_value = Path('/fake/home')
        expected_path = Path('/fake/home/.time_tracker/data.json')
        self.assertEqual(data_manager.get_data_file_path(), expected_path)

    @patch("src.data_manager.get_data_file_path")
    @patch("pathlib.Path.mkdir")
    @patch("pathlib.Path.exists")
    @patch("builtins.open", new_callable=mock_open)
    def test_initialize_data_file(self, mock_file_open, mock_exists, mock_mkdir, mock_get_path):
        mock_exists.side_effect = [False, False]
        test_path = Path("/fake/path/data.json")
        mock_get_path.return_value = test_path
        
        data_manager.initialize_data_file()

        mock_mkdir.assert_called_once_with(parents=True)
        mock_file_open.assert_called_once_with(test_path, "w")
        
        handle = mock_file_open()
        # Check that something was written, without being too specific about the number of calls
        self.assertTrue(handle.write.called)

    @patch("src.data_manager.get_data_file_path")
    @patch("src.data_manager.initialize_data_file")
    @patch("pathlib.Path.exists")
    @patch("builtins.open", new_callable=mock_open, read_data='{"test": "data"}')
    def test_read_data(self, mock_file_open, mock_exists, mock_initialize, mock_get_path):
        mock_exists.return_value = True
        mock_get_path.return_value = Path("/fake/path/data.json")
        
        data = data_manager.read_data()
        
        self.assertEqual(data, {"test": "data"})
        mock_initialize.assert_not_called()

    @patch("src.data_manager.get_data_file_path")
    @patch("src.data_manager.initialize_data_file")
    @patch("pathlib.Path.exists")
    @patch("builtins.open", new_callable=mock_open)
    def test_read_data_initializes_if_not_exists(self, mock_file_open, mock_exists, mock_initialize, mock_get_path):
        mock_exists.return_value = False
        mock_get_path.return_value = Path("/fake/path/data.json")
        
        with patch('json.load', return_value={"projects": {}, "active_session": None}):
             data_manager.read_data()
        
        mock_initialize.assert_called_once()

    @patch("src.data_manager.get_data_file_path")
    @patch("builtins.open", new_callable=mock_open)
    def test_write_data(self, mock_file_open, mock_get_path):
        test_data = {"key": "value"}
        test_path = Path("/fake/path/data.json")
        mock_get_path.return_value = test_path
        
        data_manager.write_data(test_data)

        mock_file_open.assert_called_once_with(test_path, "w")
        handle = mock_file_open()
        self.assertTrue(handle.write.called)


if __name__ == '__main__':
    unittest.main()

