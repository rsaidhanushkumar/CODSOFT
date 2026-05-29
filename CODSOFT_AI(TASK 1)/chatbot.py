import re
import math
import datetime

try:
    import requests
except ImportError:
    requests = None

try:
    import anthropic
except ImportError:
    anthropic = None


ANTHROPIC_API_KEY = "YOUR_ANTHROPIC_API_KEY"
OPENWEATHER_API_KEY = "YOUR_OPENWEATHER_API_KEY"
DEFAULT_CITY = "Hyderabad"


class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    MAGENTA = "\033[95m"
    WHITE = "\033[97m"
    DIM = "\033[2m"


def bot(text):
    print(f"\n{C.CYAN}{C.BOLD}🤖 Bot:{C.RESET} {C.WHITE}{text}{C.RESET}\n")


def err(text):
    print(f"\n{C.RED}⚠ {text}{C.RESET}\n")


class MathSolver:
    SAFE_FUNCTIONS = {
        "sqrt": math.sqrt,
        "cbrt": lambda x: x ** (1 / 3),
        "sin": lambda x: math.sin(math.radians(x)),
        "cos": lambda x: math.cos(math.radians(x)),
        "tan": lambda x: math.tan(math.radians(x)),
        "asin": lambda x: math.degrees(math.asin(x)),
        "acos": lambda x: math.degrees(math.acos(x)),
        "atan": lambda x: math.degrees(math.atan(x)),
        "log": math.log10,
        "ln": math.log,
        "log2": math.log2,
        "floor": math.floor,
        "ceil": math.ceil,
        "abs": abs,
        "round": round,
        "factorial": math.factorial,
        "gcd": math.gcd,
        "lcm": math.lcm,
        "pi": math.pi,
        "e": math.e,
    }

    MATH_TRIGGERS = [
        r"\d+\s*[\+\-\*\/\%\^]",
        r"[\+\-\*\/\%\^]\s*\d+",
        r"sqrt|cbrt|sin|cos|tan|log|ln|factorial|floor|ceil|gcd|lcm",
        r"solve|calculate|compute|evaluate|simplify|bodmas",
        r"\d+\s*percent\s+of\s+\d+",
        r"\d+\s*%\s+of\s+\d+",
    ]

    @classmethod
    def is_math(cls, text):
        return any(re.search(pattern, text.lower()) for pattern in cls.MATH_TRIGGERS)

    @classmethod
    def solve(cls, expression):
        original = expression.strip()
        expr = expression.lower()

        percent_match = re.search(r"(\d+(?:\.\d+)?)\s*(?:%|percent)\s+of\s+(\d+(?:\.\d+)?)", expr)
        if percent_match:
            percentage = float(percent_match.group(1))
            number = float(percent_match.group(2))
            result = percentage / 100 * number
            return cls.format_answer(original, result)

        for phrase in ["solve", "calculate", "compute", "evaluate", "find", "what is", "what's", "simplify", "bodmas", "the answer to", "?", "="]:
            expr = expr.replace(phrase, "")

        expr = expr.strip(" .:")
        expr = expr.replace("^", "**")
        expr = expr.replace("×", "*").replace("÷", "/")
        expr = re.sub(r"(\d)\s*x\s*(\d)", r"\1*\2", expr)

        allowed = re.compile(r"^[\d\s\+\-\*\/\%\.\(\)\,a-z]+$")
        if not allowed.match(expr):
            return "I could not understand that math expression. Use examples like sqrt(144), 2^5, sin(90), or 25% of 800."

        safe_namespace = {"__builtins__": {}}
        safe_namespace.update(cls.SAFE_FUNCTIONS)

        try:
            result = eval(expr, safe_namespace)
            return cls.format_answer(original, result)
        except ZeroDivisionError:
            return "Math error: Division by zero is not allowed."
        except Exception:
            return "I could not solve that. Try using a standard format like 3 + 4 * 2, sqrt(144), or factorial(5)."

    @staticmethod
    def format_answer(original, result):
        if isinstance(result, float):
            if result.is_integer():
                result = int(result)
            else:
                result = round(result, 6)

        return (
            f"Expression : {original}\n"
            f"Result     : {C.GREEN}{C.BOLD}{result}{C.RESET}"
        )


class DateTimeTool:
    @staticmethod
    def is_datetime(text):
        words = [
            "date", "time", "today", "day", "month", "year",
            "current time", "current date", "now"
        ]
        return any(word in text.lower() for word in words)

    @staticmethod
    def get(text):
        ist = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)
        lower = text.lower()

        only_time_words = ["time", "current time", "what time"]
        only_date_words = ["date", "today date", "current date"]

        asks_time = any(word in lower for word in only_time_words)
        asks_date = any(word in lower for word in only_date_words) or "today" in lower

        if asks_time and not asks_date:
            return f"🕐 Time: {ist.strftime('%I:%M:%S %p')} IST"

        if asks_date and not asks_time:
            return f"📅 Date: {ist.strftime('%A, %d %B %Y')}"

        if "day" in lower and not asks_time and not asks_date:
            return f"📆 Day: {ist.strftime('%A')}"

        if "month" in lower:
            return f"📅 Month: {ist.strftime('%B')}"

        if "year" in lower:
            return f"📅 Year: {ist.year}"

        return (
            f"📅 Date: {ist.strftime('%A, %d %B %Y')}\n"
            f"🕐 Time: {ist.strftime('%I:%M:%S %p')} IST"
        )


class WeatherTool:
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    @staticmethod
    def is_weather(text):
        words = ["weather", "temperature", "rain", "sunny", "cloudy", "forecast", "humidity", "wind", "hot", "cold"]
        return any(word in text.lower() for word in words)

    @staticmethod
    def extract_city(text):
        patterns = [
            r"weather (?:in|at|of|for) ([a-zA-Z ]+)",
            r"temperature (?:in|at|of|for) ([a-zA-Z ]+)",
            r"(?:in|at) ([a-zA-Z ]+)",
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()

        return DEFAULT_CITY

    @classmethod
    def get(cls, city):
        if requests is None:
            return "Install requests first using: pip install requests"

        if OPENWEATHER_API_KEY == "YOUR_OPENWEATHER_API_KEY":
            return "Weather API key is not set. Add your OpenWeather API key in the code."

        try:
            params = {
                "q": city,
                "appid": OPENWEATHER_API_KEY,
                "units": "metric",
            }

            response = requests.get(cls.BASE_URL, params=params, timeout=5)

            if response.status_code == 404:
                return f"City '{city}' not found."

            if response.status_code == 401:
                return "Invalid OpenWeather API key."

            response.raise_for_status()
            data = response.json()

            description = data["weather"][0]["description"].capitalize()
            temp = data["main"]["temp"]
            feels = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            wind = data["wind"]["speed"]
            country = data["sys"]["country"]

            return (
                f"🌦 Weather in {city}, {country}\n"
                f"Condition : {description}\n"
                f"Temp      : {temp:.1f}°C\n"
                f"Feels Like: {feels:.1f}°C\n"
                f"Humidity  : {humidity}%\n"
                f"Wind      : {wind} m/s"
            )

        except requests.exceptions.ConnectionError:
            return "No internet connection."
        except Exception as e:
            return f"Weather error: {e}"


class CareerAdvice:
    COURSE_KEYWORDS = [
        "best course", "which course", "btech course", "b tech course",
        "best branch", "which branch", "career", "engineering course",
        "cse", "ece", "eee", "mechanical", "civil", "ai ml", "data science"
    ]

    @staticmethod
    def is_career_question(text):
        lower = text.lower()
        return any(keyword in lower for keyword in CareerAdvice.COURSE_KEYWORDS)

    @staticmethod
    def answer(text):
        lower = text.lower()

        if "best course" in lower or "which is best course" in lower or "b tech" in lower or "btech" in lower:
            return (
                "For B.Tech, the best course depends on your interest.\n\n"
                "✅ CSE / AI & ML / Data Science: Best if you like coding, software, AI, and high-demand IT jobs.\n"
                "✅ ECE: Good if you like both hardware and software, electronics, telecom, and embedded systems.\n"
                "✅ Mechanical: Good if you like machines, design, manufacturing, and automobiles.\n"
                "✅ Civil: Good if you like construction, buildings, planning, and government jobs.\n\n"
                "My suggestion: If you are interested in computers and coding, choose CSE or AI & ML."
            )

        if "cse" in lower:
            return "CSE is a strong B.Tech branch for software jobs, web development, app development, AI, data science, and cybersecurity."

        if "ai" in lower or "machine learning" in lower or "data science" in lower:
            return "AI & ML / Data Science is good if you like Python, maths, data, models, and future technology jobs."

        if "ece" in lower:
            return "ECE is good if you like electronics, communication, chips, IoT, embedded systems, and also want software job options."

        return (
            "A good B.Tech course should match your interest, skills, and career goal. "
            "For software jobs, CSE is usually the best choice. For electronics plus software, ECE is good."
        )


class UnitConverter:
    CONVERSIONS = {
        ("km", "miles"): lambda x: x * 0.621371,
        ("miles", "km"): lambda x: x * 1.60934,
        ("meter", "feet"): lambda x: x * 3.28084,
        ("feet", "meter"): lambda x: x * 0.3048,
        ("cm", "inch"): lambda x: x * 0.393701,
        ("inch", "cm"): lambda x: x * 2.54,
        ("kg", "lbs"): lambda x: x * 2.20462,
        ("lbs", "kg"): lambda x: x * 0.453592,
        ("gram", "ounce"): lambda x: x * 0.035274,
        ("ounce", "gram"): lambda x: x * 28.3495,
        ("celsius", "fahrenheit"): lambda x: x * 9 / 5 + 32,
        ("fahrenheit", "celsius"): lambda x: (x - 32) * 5 / 9,
        ("celsius", "kelvin"): lambda x: x + 273.15,
        ("kelvin", "celsius"): lambda x: x - 273.15,
        ("litre", "gallon"): lambda x: x * 0.264172,
        ("gallon", "litre"): lambda x: x * 3.78541,
    }

    @staticmethod
    def is_conversion(text):
        words = ["convert", "km to", "miles to", "kg to", "lbs to", "celsius to", "fahrenheit to", "meter to", "feet to"]
        return any(word in text.lower() for word in words)

    @classmethod
    def convert(cls, text):
        match = re.search(r"(\d+(?:\.\d+)?)\s*([a-z]+)\s+(?:to|in|into)\s+([a-z]+)", text.lower())

        if not match:
            return "Use format: convert 10 km to miles"

        value = float(match.group(1))
        from_unit = match.group(2)
        to_unit = match.group(3)

        key = (from_unit, to_unit)

        if key not in cls.CONVERSIONS:
            return "This conversion is not supported yet."

        result = cls.CONVERSIONS[key](value)

        return f"📐 {value} {from_unit} = {C.GREEN}{C.BOLD}{result:.4g} {to_unit}{C.RESET}"


QUICK = {
    "hello": "Hello! How can I help you today? 😊",
    "hi": "Hi there! Ask me anything.",
    "hey": "Hey! What do you want to know?",
    "good morning": "Good morning! ☀️",
    "good evening": "Good evening! 🌙",
    "who are you": "I am an advanced Python chatbot. I can solve math, show date/time, fetch weather, convert units, and answer general questions.",
    "what can you do": "I can solve math, tell date/time, fetch weather, convert units, answer AI questions, tell jokes, and share facts.",
    "joke": "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
    "tell me a joke": "Why did the math book look sad? Because it had too many problems!",
    "fact": "Fun Fact: Honey never spoils.",
    "fun fact": "Fun Fact: A day on Venus is longer than a year on Venus.",
    "what is ai": "AI means Artificial Intelligence. It helps machines perform tasks that usually require human intelligence.",
    "what is machine learning": "Machine Learning is a part of AI where systems learn from data and improve automatically.",
    "what is deep learning": "Deep Learning uses neural networks to solve complex problems like image recognition and speech processing.",
    "what is nlp": "NLP means Natural Language Processing. It helps computers understand human language.",
}


HELP_TEXT = f"""
{C.CYAN}{C.BOLD}CHATBOT COMMANDS{C.RESET}

🧮 MATH
3 + 4 * 2
(10 + 5) * 2
2^10
sqrt(144)
sin(90)
cos(60)
log(1000)
factorial(5)
gcd(24,36)
lcm(12,18)
25% of 800

📅 DATE AND TIME
what is the date
what time is it
what day is today

🌦 WEATHER
weather in Hyderabad
temperature in Mumbai

📐 UNIT CONVERSION
convert 100 km to miles
convert 37 celsius to fahrenheit
convert 70 kg to lbs

💬 GENERAL
what is ai
what is machine learning
what is nlp
which is best course in B.Tech
which branch is best in engineering
joke
fact

exit / quit / bye
"""


class ClaudeAI:
    def __init__(self):
        self.client = None
        self.history = []
        self.initialize()

    def initialize(self):
        if anthropic is None:
            return

        if ANTHROPIC_API_KEY == "YOUR_ANTHROPIC_API_KEY":
            return

        try:
            self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        except Exception:
            self.client = None

    def ask(self, question):
        if self.client is None:
            return "I am here to help you with your doubts"

        try:
            self.history.append({"role": "user", "content": question})

            response = self.client.messages.create(
                model="claude-3-5-sonnet-latest",
                max_tokens=500,
                messages=self.history,
            )

            reply = response.content[0].text
            self.history.append({"role": "assistant", "content": reply})

            if len(self.history) > 20:
                self.history = self.history[-20:]

            return reply

        except Exception as e:
            return f"AI error: {e}"


class Chatbot:
    def __init__(self):
        self.ai = ClaudeAI()

    def respond(self, text):
        user_text = text.strip()
        lower_text = user_text.lower()

        if lower_text in ["exit", "quit", "q", "bye", "goodbye"]:
            return "__EXIT__"

        if lower_text in ["help", "commands", "?"]:
            return "__HELP__"

        for key, reply in QUICK.items():
            if lower_text == key:
                return reply

        if UnitConverter.is_conversion(lower_text):
            return UnitConverter.convert(lower_text)

        if DateTimeTool.is_datetime(lower_text):
            return DateTimeTool.get(user_text)

        if CareerAdvice.is_career_question(lower_text):
            return CareerAdvice.answer(user_text)

        if WeatherTool.is_weather(lower_text):
            city = WeatherTool.extract_city(user_text)
            return WeatherTool.get(city)

        if MathSolver.is_math(lower_text):
            return MathSolver.solve(user_text)

        return self.ai.ask(user_text)


BANNER = f"""
{C.CYAN}{C.BOLD}
╔══════════════════════════════════════════════╗
║          🤖 AI CHATBOT — PYTHON             ║
║   Maths · Weather · Date/Time · AI Support  ║
╚══════════════════════════════════════════════╝
{C.RESET}
{C.DIM}Type help for commands | Type exit to quit{C.RESET}
"""


def main():
    print(BANNER)

    chatbot = Chatbot()

    while True:
        user_input = input(f"{C.GREEN}{C.BOLD}You:{C.RESET} ").strip()

        if not user_input:
            err("Please enter a message.")
            continue

        response = chatbot.respond(user_input)

        if response == "__EXIT__":
            bot("Goodbye! Have a great day")
            break

        if response == "__HELP__":
            print(HELP_TEXT)
            continue

        bot(response)


if __name__ == "__main__":
    main()
