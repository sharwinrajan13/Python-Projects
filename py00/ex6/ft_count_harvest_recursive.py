def ft_count_harvest_recursive():
    num = int(input("Days until harvest: "))
    
    def recursive(i, n):
        if i > n:
            print("Harvest time!")
            return
        print(f"Day {i}")
        recursive(i + 1, n)

    recursive(1, num)