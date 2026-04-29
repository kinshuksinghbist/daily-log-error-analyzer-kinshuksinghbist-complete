from additional_module import count_error_lines, get_daily_errors


def main() -> None:
    log_path = "logs.txt"
    total_errors = count_error_lines(log_path)
    print("Total ERROR lines:", total_errors)
    
    daily_errors = get_daily_errors(log_path)
    print("Daily ERROR lines:", daily_errors)



if __name__ == "__main__":
    main()
