from logger import log
import validators
from csv_writer import save_to_csv


def test_function(payload, rules):
    PASSED = 0
    FAILED = 0

    print("\n=== Starting new test case ===\n")
    log("\n=== Starting new test case ===\n")

    for field, rule_list in rules.items():

        value = payload.get(field)

        for rule_name in rule_list:

            validator_function = getattr(validators, rule_name)

            result = validator_function(value)

            if result:
                print(f"{field} - {rule_name}: PASSED")
                print("200")
                PASSED += 1
                log(f"{field} - {rule_name}: PASSED")
            else:
                print(f"{field} - {rule_name}: FAILED")
                print("400")
                FAILED += 1
                log(f"{field} - {rule_name}: FAILED")

    TOTAL = PASSED + FAILED
    RATE = (PASSED / TOTAL * 100) if TOTAL > 0 else 0

    summary = (
        f"\n--- Summary for this test ---\n"
        f"Total tests: {TOTAL}\n"
        f"Passed: {PASSED}\n"
        f"Failed: {FAILED}\n"
        f"Success rate: {RATE:.2f}%\n"
    )

    save_to_csv(PASSED, FAILED)
    print(summary)
    log(summary)