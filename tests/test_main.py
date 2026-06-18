from unittest.mock import patch


@patch("main.setup_logging")
def test_main_loop_exit_on_keyboard(mock_logging):
    import main
    with patch("builtins.input", side_effect=KeyboardInterrupt):
        try:
            main.main()
        except KeyboardInterrupt:
            pass
