import argparse
from datetime import date, datetime

import yfinance as yf
import matplotlib.pyplot as plt

DEFAULT_START_DATE = '2024-06-01'


def parse_date(value):
    try:
        return datetime.strptime(value, '%Y-%m-%d').date().isoformat()
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"invalid date '{value}', expected YYYY-MM-DD"
        ) from exc


def parse_args():
    parser = argparse.ArgumentParser(
        description='Plot normalized stock/index performance for selected tickers.'
    )
    parser.add_argument(
        '--start-date',
        default=DEFAULT_START_DATE,
        type=parse_date,
        help=f'start date in YYYY-MM-DD format (default: {DEFAULT_START_DATE})',
    )
    parser.add_argument(
        '--end-date',
        default=date.today().isoformat(),
        type=parse_date,
        help='end date in YYYY-MM-DD format (default: today)',
    )
    args = parser.parse_args()

    if args.end_date < args.start_date:
        parser.error('--end-date must be on or after --start-date')

    return args

# Define tickers (adjusting for Yahoo formats)
tickers = {
    'TMO': 'TMO',
    'S&P 500': '^GSPC',
   # 'ASML': 'ASML',
    #'NVDA': 'NVDA',
    #'CSF': 'CSF',
    #'AIR': 'AIR.PA',       # Airbus (Paris)
    'KOMB': 'KOMB.PR'      # Komerční banka (Prague); use 'KOMB.CZ' if this fails
}

def main():
    args = parse_args()

    # Download data
    data = yf.download(
        list(tickers.values()),
        start=args.start_date,
        end=args.end_date,
    )['Close']

    # Normalize and rename columns
    normalized_data = data / data.iloc[0] * 100
    normalized_data.columns = tickers.keys()

    # Plot
    plt.figure(figsize=(14, 8))
    for column in normalized_data.columns:
        plt.plot(normalized_data.index, normalized_data[column], label=column)

    plt.title(
        'Normalized Performance (Close Prices) - '
        f'TMO, ASML, NVDA, CSF, AIR, KOMB, S&P 500 ({args.start_date} to {args.end_date})'
    )
    plt.xlabel('Date')
    plt.ylabel('Normalized Price (Base 100)')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    print(data.head())


if __name__ == '__main__':
    main()
