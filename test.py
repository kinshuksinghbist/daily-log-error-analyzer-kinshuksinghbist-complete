import pytest
from additional_module import count_error_lines, get_daily_errors

def test_log_error_counts(tmp_path):
    # Sample string with known truth values
    sample_logs = """2024-02-01 09:15:23 - INFO - Candidate 123 started test
2024-02-01 09:17:10 - ERROR - Question service timeout
2024-02-01 09:17:20 - ERROR - Question service timeout
2024-02-01 10:01:05 - INFO - Candidate 123 completed test
2024-02-02 11:05:45 - ERROR - Proctoring video upload failed
2024-02-02 11:07:00 - WARNING - Slow network detected
2024-02-02 12:00:00 - ERROR - Results API failed
2024-02-03 08:00:00 - INFO - Daily maintenance
malformed line without expected format
2024-02-03 09:00:00 - ERROR - Login service unavailable"""

    # Write sample string to a temporary file
    log_file = tmp_path / "test_logs.txt"
    log_file.write_text(sample_logs)
    log_path = str(log_file)

    # Truth values based on the sample string
    expected_total_errors = 5
    expected_daily_errors = {
        "2024-02-01": 2,
        "2024-02-02": 2,
        "2024-02-03": 1
    }

    # Assert total errors
    assert count_error_lines(log_path) == expected_total_errors

    # Assert daily errors map
    assert get_daily_errors(log_path) == expected_daily_errors