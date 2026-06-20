import unittest
from unittest.mock import patch
import io
import hangman

class TestHangman(unittest.TestCase):

    @patch('hangman.random.choice')
    @patch('hangman.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_win_scenario(self, mock_stdout, mock_input, mock_choice):
        # Mock the word selection to be "python"
        mock_choice.return_value = "python"
        
        # Simulate inputs for a winning game and then not playing again
        # Guesses: p, y, t, h, o, n, and "no" for play again
        mock_input.side_effect = ['p', 'y', 't', 'h', 'o', 'n', 'no']
        
        hangman.main()
        
        output = mock_stdout.getvalue()
        self.assertIn("Welcome to Hangman!", output)
        self.assertIn("Word: p _ _ _ _ _", output)
        self.assertIn("Congratulations! You guessed the word 'python' and won!", output)
        self.assertIn("Thanks for playing! Goodbye.", output)

    @patch('hangman.random.choice')
    @patch('hangman.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_loss_scenario(self, mock_stdout, mock_input, mock_choice):
        mock_choice.return_value = "python"
        
        # Guesses: 6 incorrect ones (a, b, c, d, e, f), then 'no' to not play again
        mock_input.side_effect = ['a', 'b', 'c', 'd', 'e', 'f', 'no']
        
        hangman.main()
        
        output = mock_stdout.getvalue()
        self.assertIn("Incorrect guesses: 5/6", output)
        self.assertIn("Game Over! You ran out of guesses. The word was 'python'.", output)

    @patch('hangman.random.choice')
    @patch('hangman.input')
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_invalid_and_duplicate_input(self, mock_stdout, mock_input, mock_choice):
        mock_choice.return_value = "python"
        
        # Guesses:
        # 1. 'ab' (invalid length)
        # 2. '1' (non-alphabetic)
        # 3. 'p' (correct)
        # 4. 'p' (duplicate)
        # 5. 'y', 't', 'h', 'o', 'n' (win)
        # 6. 'no' (exit)
        mock_input.side_effect = ['ab', '1', 'p', 'p', 'y', 't', 'h', 'o', 'n', 'no']
        
        hangman.main()
        
        output = mock_stdout.getvalue()
        self.assertIn("Invalid input. Please enter a single letter from A-Z.", output)
        self.assertIn("You already guessed 'p'. Try a different letter.", output)
        self.assertIn("Congratulations! You guessed the word 'python' and won!", output)

if __name__ == '__main__':
    unittest.main()
