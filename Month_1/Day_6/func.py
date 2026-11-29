def main():
    price = float(input("Price: "))
    percent = float(input("Discount %: "))
    print(f"Final Price: {apply_discount(price, percent)}")


def apply_discount(price, discount_percent):
    if price < 0 or not (0 <= discount_percent <= 100):
        raise ValueError("Invalid price or discount percentage")
    return price - (price * discount_percent / 100)


if __name__ == "__main__":
    main()