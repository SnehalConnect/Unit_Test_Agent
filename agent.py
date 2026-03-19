import os
from dataclasses import dataclass
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


@dataclass
class UnitTestRequest:
    language: str
    framework: str
    source_code: str


class UnitTestAgent:
    def generate_tests(self, req: UnitTestRequest) -> str:
        prompt = f"""
Generate unit tests for the following code.

Rules:
- Use {req.framework}
- Cover happy path, edge cases, invalid inputs, exceptions
- Keep tests deterministic
- Return only test code

Code:
{req.source_code}
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
        )

        return response.choices[0].message.content