from utils.helpers import read_text


def test_read_text_nonexistent(tmp_path):
    import pytest
    nonexistent = tmp_path / "missing.txt"
    with pytest.raises(FileNotFoundError):
        read_text(str(nonexistent))
