import pandas as pd


def load_logs(file):
    return pd.read_csv(file)


def analyze_logs(df):
    success = df[df['status'] == 'success']
    failed = df[df['status'] == 'failed']

    # Suspicious users (3+ failed logins)
    counts = failed['username'].value_counts()
    suspicious_users = counts[counts >= 3].index.tolist()

    return {
        "total_events": len(df),
        "successful_logins": len(success),
        "failed_logins": len(failed),
        "suspicious_users": suspicious_users,
    }
