

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_daily_analytics",
            "description": "Get daily analytics data for a specific date.",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {
                        "type": "string",
                        "description": "The date for which to retrieve daily analytics data (format: YYYY-MM-DD)."
                    }
                },
                "required": ["date"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_hourly_analytics",
            "description": "Get hourly analytics data for a specific date and hour.",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {
                        "type": "string",
                        "description": "The date for which to retrieve hourly analytics data (format: YYYY-MM-DD)."
                    },
                    "hour": {
                        "type": "string",
                        "description": "The hour for which to retrieve hourly analytics data (format: HH)."
                    }
                },
                "required": ["date", "hour"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_driver_analytics",
            "description": "Get driver analytics data for a specific driver ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "driver_id": {
                        "type": "string",
                        "description": "The ID of the driver for which to retrieve analytics data."
                    }
                },
                "required": ["driver_id"]
            }
        }
    }
]