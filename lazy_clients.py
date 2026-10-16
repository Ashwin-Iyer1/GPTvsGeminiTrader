"""Lazy optional legacy integrations. Importing the project opens no connections."""
import os


class TradingClientProxy:
    def __init__(self):
        self._client = None

    def __getattr__(self, name):
        if self._client is None:
            from alpaca.trading.client import TradingClient
            key, secret = os.getenv('Alpaca_API_KEY'), os.getenv('Alpaca_SECRET_KEY')
            if not key or not secret:
                raise ValueError('Configure Alpaca paper credentials before using the legacy broker')
            self._client = TradingClient(key, secret, paper=True)
        return getattr(self._client, name)


class DatabaseProxy:
    def __init__(self):
        self._connection = None

    def __getattr__(self, name):
        if self._connection is None or self._connection.closed:
            import psycopg2
            url = os.getenv('SCHEMATOGO_URL')
            if not url:
                raise ValueError('SCHEMATOGO_URL is required for explicit legacy database operations')
            self._connection = psycopg2.connect(url, connect_timeout=10)
        return getattr(self._connection, name)


class NotificationProxy:
    def sendmail(self, sender, recipient, message):
        # Notifications are optional even for an explicitly enabled paper run.
        if os.getenv('ENABLE_NOTIFICATIONS') != '1':
            return
        import smtplib
        password = os.getenv('EmailPass')
        if not sender or not password or not os.getenv('phonenumber'):
            raise ValueError('Notification configuration is incomplete')
        with smtplib.SMTP('smtp.gmail.com', 587, timeout=20) as server:
            server.starttls()
            server.login(sender, password)
            server.sendmail(sender, recipient, message)
