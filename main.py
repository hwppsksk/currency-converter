rates = {'USD': 1.0, 'EUR': 0.85, 'CNY': 6.5}

def convert(amount, from_cur, to_cur):
    if from_cur not in rates or to_cur not in rates:
        raise ValueError("无效货币")
    return amount * (rates[to_cur] / rates[from_cur])

def main():
    try:
        amount = float(input("金额: "))
        from_cur = input("从 (USD/EUR/CNY): ").upper()
        to_cur = input("到 (USD/EUR/CNY): ").upper()
        result = convert(amount, from_cur, to_cur)
        print(f"结果: {result:.2f} {to_cur}")
    except ValueError as e:
        print(e)

main()
