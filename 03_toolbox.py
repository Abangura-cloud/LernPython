global_count = 0  # Global scope


def increment() -> None:
    global global_count  # Required to modify global_count in Python!
    global_count += 1
    local_temp = 10  # Local to increment()
    if local_temp > 5:
        block_msg = 'Groß'  # Stays visible in the whole function!
    print(block_msg)  # WORKS in Python! Prints 'Groß'
def main():
    increment()

if __name__ == '__main__':
    main()
    