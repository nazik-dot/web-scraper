from datetime import datetime, timedelta
def filter_transactions_by_date(transactions: dict, start_date: datetime, end_date: datetime):
    for transaction_id, details in transactions.items():
        transaction_date = datetime.strptime(details['date'], '%Y-%m-%d')
        if start_date <= transaction_date <= end_date:
            yield transaction_id, details
def generate_monthly_report(transactions: dict, year, month):
    start_date = datetime(year, month, 1)
    end_date = start_date + timedelta(days = 32)
    end_date = end_date.replace(day=1) - timedelta(days = 1)
    report = []
    total_income = 0
    total_expenses = 0
    for transaction_id, details in filter_transactions_by_date(transactions, start_date, end_date):
        date = details['date']
        amount = details['amount']
        category = details['category']
        report.append(f"ID: {transaction_id}, Date: {date}, Amount: {amount}, Category: {category}")
        if amount > 0:
            total_income += amount
        else:
            total_expenses += abs(amount)
    report_summary = f"\nReport for {year}-{month}:\n"
    report_summary += f"Total income: {total_income}\n"
    report_summary += f"General costs: {total_expenses}\n"
    report_summary += f"Net profit: {total_income - total_expenses}\n"
    return '\n'.join(report) + report_summary
def export_to_file(report, file_path):
    with open(file_path, 'w', encoding = 'utf-8') as file:
        file.write(report)
        print(f"Report is successfily exported to {file_path}")