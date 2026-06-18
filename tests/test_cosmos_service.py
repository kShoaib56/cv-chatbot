def test_get_history_no_container():
    from services.cosmos_service import get_history
    result = get_history("test-session")
    assert result == []
