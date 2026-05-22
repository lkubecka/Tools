import argparse
from datetime import date, datetime

import plotly.graph_objects as go
import yfinance as yf

DEFAULT_START_DATE = '2024-06-01'
PLOT_CONFIG = {
    'scrollZoom': True,
    'displayModeBar': True,
    'displaylogo': False,
    'responsive': True,
}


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
    fig = go.Figure()
    for column in normalized_data.columns:
        fig.add_trace(
            go.Scatter(
                x=normalized_data.index,
                y=normalized_data[column],
                mode='lines',
                name=column,
                hovertemplate='%{x|%Y-%m-%d}<br>%{y:.2f}<extra>%{fullData.name}</extra>',
            )
        )

    fig.update_layout(
        title=(
            'Normalized Performance (Close Prices) - '
            f'TMO, ASML, NVDA, CSF, AIR, KOMB, S&P 500 ({args.start_date} to {args.end_date})'
        ),
        xaxis_title='Date',
        yaxis_title='Normalized Price (Base 100)',
        hovermode='x unified',
        dragmode='zoom',
        template='plotly_white',
        legend_title_text='Ticker',
        xaxis={
            'showgrid': True,
            'rangeslider': {'visible': True},
        },
        yaxis={'showgrid': True},
    )
    fig.show(config=PLOT_CONFIG)

    print('Interactive controls: drag to box-zoom, scroll to zoom, use the modebar to pan or reset.')

    print(data.head())


if __name__ == '__main__':
    main()
