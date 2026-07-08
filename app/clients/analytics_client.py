import httpx

class AnalyticsClient:
    def __init__(self):
        pass

    def get_daily_analytics(self, date: str):
        response = httpx.get(
            "http://localhost:8081/ride/analytics/daily",
            params={"date": date}
        )

        print(f"Daily analytics status code: {response.status_code}")
        return response.json()

    def get_hourly_analytics(self, dateHour: str):
        response = httpx.get(
            "http://localhost:8081/ride/analytics/hourly",
            params={"dateHour": dateHour}
        )

        print(f"Hourly analytics status code: {response.status_code}")
        return response.json()

    def get_driver_analytics(self, driverId: str):
        response = httpx.get(
            "http://localhost:8081/ride/analytics/driver",
            params={"driverId": driverId}
        )
        print(f"Driver analytics status code: {response.status_code}")
        return response.json()