# Python AI Chatbot

A command-line Python chatbot that can answer common questions, solve math problems, show date/time, fetch weather, convert units, and optionally use Anthropic Claude for general AI responses.

## Features

- Math solver for arithmetic, percentages, trigonometry, logs, factorials, GCD, and LCM
- Date and time responses using IST
- Weather lookup using OpenWeather
- Unit conversion for distance, weight, temperature, and volume
- Quick answers for AI, machine learning, NLP, jokes, and facts
- Basic B.Tech course and branch advice
- Optional Claude AI fallback for general questions

## Requirements

- Python 3.9 or newer
- Optional packages:
  - `requests` for weather
  - `anthropic` for Claude AI responses

Install optional dependencies:

```bash
pip install requests anthropic
```

If you only want math, date/time, conversions, and built-in quick replies, you can run the chatbot without installing these packages.

## Setup

Open `chatbot.py` and update these values if you want weather and Claude support:

```python
ANTHROPIC_API_KEY = "YOUR_ANTHROPIC_API_KEY"
OPENWEATHER_API_KEY = "YOUR_OPENWEATHER_API_KEY"
DEFAULT_CITY = "Hyderabad"
```

- Get an OpenWeather API key from OpenWeather.
- Get an Anthropic API key from Anthropic.
- Leave the placeholders unchanged if you do not need those features.

## Run

From the project folder, run:

```bash
python chatbot.py
```

Then type a message into the terminal. Use `help` to see available commands, or `exit` to quit.

## Example Commands

```text
3 + 4 * 2
sqrt(144)
25% of 800
what time is it
weather in Hyderabad
convert 100 km to miles
convert 37 celsius to fahrenheit
what is ai
which is best course in B.Tech
joke
```

## Notes

- Weather will not work until `requests` is installed and `OPENWEATHER_API_KEY` is set.
- Claude AI fallback will not work until `anthropic` is installed and `ANTHROPIC_API_KEY` is set.
- If Claude is not configured, the chatbot still runs and gives a default fallback message for unsupported questions.

