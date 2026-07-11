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
        print(f"Daily analytics response: {response.json()}")
        return response.json()

    def get_hourly_analytics(self, date: str, hour: str):
        response = httpx.get(
            "http://localhost:8081/ride/analytics/hourly",
            params={
                "date": date,
                "hour": hour
            }
        )

        print(f"Hourly analytics status code: {response.status_code}")
        print(f"Hourly analytics response: {response.json()}")
        return response.json()

    def get_driver_analytics(self, driverId: str):
        response = httpx.get(
            "http://localhost:8081/ride/analytics/driver",
            params={"driverId": driverId}
        )
        print(f"Driver analytics status code: {response.status_code}")
        print(f"Driver analytics response: {response.json()}")
        return response.json()