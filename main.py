from datetime import datetime


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Legacy paper trading. The offline comparison UI is in studio/.")
    parser.add_argument('--paper-orders', action='store_true', help='Enable broker orders, database writes and configured notifications')
    args = parser.parse_args()
    if not args.paper_orders:
        print('No external actions. Run python -m http.server 4192 and open /studio/ for the offline comparison lab.')
        return
    if datetime.now().isoweekday() > 5:
        print("It's the weekend, no trading today")
        return
    import script
    script.initAcc()
    script.margin()
    script.main()
    script.TableValue()


if __name__ == '__main__':
    main()
