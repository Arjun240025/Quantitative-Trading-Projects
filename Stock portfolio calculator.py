# Why This Calculator Is Essential:

# Get clear insights into each stock position's value and performance.
# Calculate total portfolio value, profit/loss, and percentage returns.
# Identify profitable stocks and those that need attention instantly.
# Expand your Python skills with a practical, finance-focused project.

# Where Can You Use It?

# Personal Finance Management: Track your portfolio anytime.

import os


# ============================================================================
# CELL 1: DECORATION (WELCOME BANNER & SCREEN SETUP)
# ============================================================================

def clear_screen():
    """Clear the terminal screen for better user experience."""
    os.system('cls' if os.name == 'nt' else 'clear')


def display_welcome():
    """Display the welcome banner and program instructions."""
    print("=" * 60)
    print(" 📊 STOCK PORTFOLIO SUMMARY CALCULATOR 📊 ")
    print("=" * 60)
    print("This program will help you analyze your stock portfolio.")
    print("You'll enter information for 3 stocks and get a summary report.")
    print("=" * 60)


# ============================================================================
# CELL 2: STOCK PORTFOLIO COLLECTION
# ============================================================================

def collect_stock_info():
    """Collect symbol, buy price, current price, and share count for 3 stocks."""
    symbols = []
    purchase_prices = []
    current_prices = []
    share_counts = []

    for i in range(3):
        print(f"\n📈 Stock #{i+1} Information:")

        # Get stock symbol
        symbol = input("  Enter stock symbol (e.g., AAPL): ").upper()
        symbols.append(symbol)

        # Get purchase price with error handling
        while True:
            try:
                purchase_price = float(input(f"  Enter purchase price for {symbol} ($): "))
                if purchase_price <= 0:
                    print("  ❌ Price must be greater than zero. Try again.")
                    continue
                purchase_prices.append(purchase_price)
                break
            except ValueError:
                print("  ❌ Invalid input. Please enter a numeric value.")

        # Get current price with error handling
        while True:
            try:
                current_price = float(input(f"  Enter current price for {symbol} ($): "))
                if current_price <= 0:
                    print("  ❌ Price must be greater than zero. Try again.")
                    continue
                current_prices.append(current_price)
                break
            except ValueError:
                print("  ❌ Invalid input. Please enter a numeric value.")

        # Get number of shares with error handling
        while True:
            try:
                shares = float(input(f"  Enter number of shares for {symbol}: "))
                if shares <= 0:
                    print("  ❌ Share count must be greater than zero. Try again.")
                    continue
                share_counts.append(shares)
                break
            except ValueError:
                print("  ❌ Invalid input. Please enter a numeric value.")

    return symbols, purchase_prices, current_prices, share_counts


# ============================================================================
# CELL 3: PORTFOLIO CALCULATION & SUMMARY DISPLAY
# ============================================================================

def calculate_metrics(symbols, purchase_prices, current_prices, share_counts):
    """Calculate position values, dollar/percent gains, and portfolio totals."""
    position_values = []
    dollar_gains = []
    percent_gains = []

    for i in range(len(symbols)):
        position_value = current_prices[i] * share_counts[i]
        position_values.append(position_value)

        cost_basis = purchase_prices[i] * share_counts[i]
        dollar_gain = position_value - cost_basis
        dollar_gains.append(dollar_gain)

        percent_gain = (dollar_gain / cost_basis) * 100
        percent_gains.append(percent_gain)

    total_value = sum(position_values)
    total_cost = sum([purchase_prices[i] * share_counts[i] for i in range(len(symbols))])
    total_gain_dollars = sum(dollar_gains)
    total_gain_percent = (total_gain_dollars / total_cost) * 100

    return position_values, dollar_gains, percent_gains, (
        total_value, total_cost, total_gain_dollars, total_gain_percent
    )


def display_summary(symbols, purchase_prices, current_prices, share_counts,
                    position_values, dollar_gains, percent_gains, portfolio_totals):
    """Display a comprehensive summary of the portfolio."""
    total_value, total_cost, total_gain_dollars, total_gain_percent = portfolio_totals

    print("\n" + "=" * 70)
    print(f"{'STOCK PORTFOLIO SUMMARY':^70}")
    print("=" * 70)
    print(f"{'Symbol':<10}{'Shares':<10}{'Buy Price':<12}{'Current':<12}{'Value':<15}{'Gain/Loss':<15}{'%':<8}")
    print("-" * 70)

    for i in range(len(symbols)):
        print(
            f"{symbols[i]:<10}"
            f"{share_counts[i]:<10g}"
            f"${purchase_prices[i]:<11.2f}"
            f"${current_prices[i]:<11.2f}"
            f"${position_values[i]:<14.2f}"
            f"${dollar_gains[i]:<14.2f}"
            f"{percent_gains[i]:<7.2f}%"
        )

    print("-" * 70)
    print(
        f"{'TOTAL':<10}{'':<10}{'':<12}{'':<12}"
        f"${total_value:<14.2f}"
        f"${total_gain_dollars:<14.2f}"
        f"{total_gain_percent:<7.2f}%"
    )
    print("=" * 70)

    print("\n📊 PORTFOLIO ANALYSIS:")
    print("-" * 30)

    best_stock_index = percent_gains.index(max(percent_gains))
    worst_stock_index = percent_gains.index(min(percent_gains))

    print(f"🔼 Best performer: {symbols[best_stock_index]} ({percent_gains[best_stock_index]:.2f}%)")
    print(f"🔽 Worst performer: {symbols[worst_stock_index]} ({percent_gains[worst_stock_index]:.2f}%)")

    if total_gain_dollars > 0:
        print(f"🟢 Overall portfolio is UP {total_gain_percent:.2f}% (${total_gain_dollars:.2f})")
    elif total_gain_dollars < 0:
        print(f"🔴 Overall portfolio is DOWN {abs(total_gain_percent):.2f}% (${total_gain_dollars:.2f})")
    else:
        print("⚪ Overall portfolio is EVEN (no gain or loss)")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Main function to run the portfolio calculator."""
    clear_screen()
    display_welcome()

    # Collect information
    symbols, purchase_prices, current_prices, share_counts = collect_stock_info()

    # Calculate metrics
    position_values, dollar_gains, percent_gains, portfolio_totals = calculate_metrics(
        symbols, purchase_prices, current_prices, share_counts
    )

    # Display summary
    display_summary(
        symbols, purchase_prices, current_prices, share_counts,
        position_values, dollar_gains, percent_gains, portfolio_totals
    )

    # Closing message
    print("\nThank you for using the Stock Portfolio Summary Calculator!")


if __name__ == "__main__":
    main()