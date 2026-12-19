from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_9061c4():
    raw = [" alpha ", "bravo\n", "  ", "echo"]
    assert process_data(raw) == ["alpha", "bravo", "echo"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
