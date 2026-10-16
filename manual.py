"""Explicit legacy manual run. Importing this module is inert."""
def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('platform', choices=['gemini', 'openai'])
    parser.add_argument('--paper-orders', action='store_true')
    args = parser.parse_args()
    if not args.paper_orders:
        parser.error('The manual broker path requires --paper-orders. Use studio/ for offline scenarios.')
    import script
    import Gemini
    import chatGPT
    provider = Gemini if args.platform == 'gemini' else chatGPT
    symbols = provider.main()
    # One attempt: do not duplicate orders after a partially successful basket.
    script.buy_multiple_eql_amts(symbols, 3000 / len(symbols), args.platform)


if __name__ == '__main__':
    main()
