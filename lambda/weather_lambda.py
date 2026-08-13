"""
current-weather Lambda function
--------------------------------
Action group handler for the Self-Employment Bedrock Agent.
Returns current weather for a specified city, invoked by the agent's
'current-weather' action group when a user asks a weather-related question.

Parameters expected from the agent (via event['parameters']):
    city  (string, required) - name of the city
    units (string, optional) - 'Fahrenheit' or 'Celsius' (defaults to 'Fahrenheit')
"""

import json


def lambda_handler(event, context):
    action_group = event["actionGroup"]
    function = event["function"]
    parameters = event.get("parameters", [])

    # Extract 'city' and 'units' from the parameters Bedrock sends
    city = None
    units = "Fahrenheit"

    for param in parameters:
        if param["name"] == "city":
            city = param["value"]
        elif param["name"] == "units":
            units = param["value"]

    print(f"City: {city}, Units: {units}")

    if not city:
        response_body = {
            "TEXT": {
                "body": "I couldn't identify a city in your request. "
                        "Could you confirm which city you'd like the weather for?"
            }
        }
    else:
        # Placeholder logic - swap this out for a real weather API call
        # (e.g. OpenWeatherMap) in a production deployment.
        temperature = 75 if units.lower().startswith("f") else 24
        response_body = {
            "TEXT": {
                "body": f"The weather in {city} is {temperature} degrees {units} and sunny!"
            }
        }

    action_response = {
        "actionGroup": action_group,
        "function": function,
        "functionResponse": {
            "responseBody": response_body
        }
    }

    function_response = {
        "response": action_response,
        "messageVersion": event["messageVersion"]
    }

    print(f"Response: {json.dumps(function_response)}")
    return function_response
