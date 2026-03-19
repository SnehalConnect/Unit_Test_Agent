import sys
from agent import UnitTestAgent, UnitTestRequest


def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_tests.py <file.py>")
        return

    file_path = sys.argv[1]

    with open(file_path, "r") as f:
        code = f.read()

    agent = UnitTestAgent()

    request = UnitTestRequest(
        language="Python",
        framework="pytest",
        source_code=code
    )

    tests = agent.generate_tests(request)

    output_file = f"test_{file_path.split('/')[-1]}"
    with open(output_file, "w") as f:
        f.write(tests)

    print(f"✅ Tests generated: {output_file}")


if __name__ == "__main__":
    main()