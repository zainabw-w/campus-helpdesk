def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a number greater than 0.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a whole number greater than 0.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main():
    num_files = get_positive_int("How many files are in the backup? ")

    total_mb = 0.0
    for i in range(1, num_files + 1):
        size_mb = get_positive_float(f"Enter size of file {i} (in MB): ")
        total_mb += size_mb

    storage_gb = get_positive_float("Available storage (in GB): ")
    speed_mbps = get_positive_float("Transfer speed (in Mbps): ")

    # Extra feature: ask how many backup copies to keep
    copies = get_positive_int("How many backup copies do you want? ")

    needed_mb = total_mb * copies
    available_mb = storage_gb * 1024  # 1 GB = 1024 MB
    estimated_seconds = (needed_mb * 8) / speed_mbps

    print("\n--- Backup Summary ---")
    print(f"Single backup size: {total_mb:.2f} MB")
    print(f"Total size for {copies} copy/copies: {needed_mb:.2f} MB")
    print(f"Available storage: {available_mb:.2f} MB")
    print(f"Estimated time: {estimated_seconds:.2f} seconds")

    if needed_mb <= available_mb:
        print("Result: The backup FITS.")
        
        if total_mb >= 0.8 * available_mb:
    print("Warning: Low space after backup (80% or more used).")
        # Extra feature: low-space warning if over 80% full
        if needed_mb >= 0.8 * available_mb:
            print("Warning: Low space after backup (80% or more used).")
    else:
        print("Result: The backup DOES NOT FIT.")


if __name__ == "__main__":
    main()


